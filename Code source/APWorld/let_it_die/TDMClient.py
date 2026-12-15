"""Read native AP saves without writing them; own durable, isolated TDM checks."""
from __future__ import annotations
import asyncio,copy,hashlib,json
from pathlib import Path
from . import TDM
from .CheckInbox import atomic,unique_object
from .SaveFile import read_brg_save,get_main_uid

MAX_BYTES=16*1024*1024;MAX_RECORDS=50000
def digest(value):return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=True).encode()).hexdigest()

def snapshot(root):
    uid=get_main_uid(root);soul=root.get('soul')
    if type(soul)is not dict:raise ValueError('TDM save soul missing')
    score=TDM.integer(soul.get('tdm_point'),0,2**31-1)
    table=root.get('fortresult',{});records=[];visited=0
    def walk(value,depth):
        nonlocal visited
        visited+=1
        if visited>MAX_RECORDS*4 or depth>6:raise ValueError('TDM result table capacity')
        if type(value)is dict:
            if 'rid'in value:
                # Native records carry the owner UID; never infer ownership
                # from a target name, list position or a recursive search.
                if str(value.get('uid'))!=uid:return
                rid=value['rid']
                if type(rid)is not str or not 1<=len(rid)<=256:return
                if value.get('type')!='ASSAULT':return
                rank=value.get('t_tdm_rank');result=value.get('result')
                if rank not in TDM.RANK_IDS or result not in ('SUCCESS','FAILED'):return
                identity=digest([uid,rid]);records.append((identity,rank,result));return
            for child in value.values():
                if type(child)in(dict,list):walk(child,depth+1)
        elif type(value)is list:
            for child in value:walk(child,depth+1)
        else:raise ValueError('Invalid native TDM result table')
    if type(table)not in(dict,list):raise ValueError('Invalid native TDM result table')
    walk(table,0)
    identities=[row[0]for row in records]
    if len(identities)!=len(set(identities)):raise ValueError('Duplicate native raid identity')
    return digest(uid),score,records

class TDMJournal:
    def __init__(self,path,context,policy):
        context.validate();self.path=Path(path);self.policy=policy;self.locations=TDM.checks(policy);self.ids=frozenset(r['code']for r in self.locations)
        self.binding=digest([context.run.hex(),context.config.hex(),policy])
        self.state=dict(schema=1,binding=self.binding,uid=None,baseline=False,peak=0,wins=[0]*15,seen=[],pending=[],confirmed=[],goal=False)
        if self.path.exists():
            if self.path.stat().st_size>MAX_BYTES:raise ValueError('TDM journal size')
            envelope=json.loads(self.path.read_bytes(),object_pairs_hook=unique_object)
            if type(envelope)is not dict or set(envelope)!={'state','sha256'}or envelope['sha256']!=digest(envelope['state']):raise ValueError('TDM journal integrity')
            value=envelope['state']
            if type(value)is not dict or set(value)!=set(self.state)or value['schema']!=1 or value['binding']!=self.binding:raise ValueError('TDM journal run/config identity')
            if value['uid']is not None and (type(value['uid'])is not str or len(value['uid'])!=64):raise ValueError('TDM journal owner')
            if type(value['baseline'])is not bool or type(value['goal'])is not bool:raise ValueError('TDM journal flags')
            TDM.integer(value['peak'],0,2**31-1)
            if type(value['wins'])is not list or len(value['wins'])!=15:raise ValueError('TDM win counters')
            for count in value['wins']:TDM.integer(count,0,policy['victories_per_rank'])
            for key in ('seen','pending','confirmed'):
                values=value[key]
                if type(values)is not list or len(values)>MAX_RECORDS or len(values)!=len(set(values)):raise ValueError('TDM journal set')
                if key=='seen':
                    if any(type(s)is not str or len(s)!=64 or any(c not in '0123456789abcdef'for c in s)for s in values):raise ValueError('TDM raid identity')
                elif any(type(n)is not int or n not in self.ids for n in values):raise ValueError('TDM check identity')
            if set(value['pending'])&set(value['confirmed']):raise ValueError('TDM confirmations overlap')
            self.state=value
    def _store(self,state):
        if state==self.state:return
        raw=json.dumps(dict(state=state,sha256=digest(state)),sort_keys=True,separators=(',',':')).encode('ascii')
        if len(raw)>MAX_BYTES:raise ValueError('TDM journal capacity')
        self.path.parent.mkdir(parents=True,exist_ok=True);atomic(self.path,raw);self.state=state
    def confirm(self,checked):
        checked=set(checked)
        if not checked<=self.ids:raise ValueError('Foreign TDM confirmation')
        state=copy.deepcopy(self.state);state['confirmed']=sorted(set(state['confirmed'])|checked);state['pending']=sorted(set(state['pending'])-checked)
        # Server confirmations remain authoritative after journal recovery.
        for row in self.locations:
            if row['code']in checked:
                if row['kind']=='tdm_score':state['peak']=max(state['peak'],row['value'])
                if row['kind']=='tdm_victory':state['wins'][row['rank']]=max(state['wins'][row['rank']],row['value'])
        self._store(state)
    def observe(self,observed):
        owner,score,records=observed;state=copy.deepcopy(self.state)
        if state['uid']is not None and state['uid']!=owner:raise ValueError('TDM save owner changed')
        state['uid']=owner;state['peak']=max(state['peak'],score);seen=set(state['seen'])
        for identity,rank,result in records:
            if identity in seen:continue
            if len(seen)>=MAX_RECORDS:raise ValueError('TDM raid history capacity')
            seen.add(identity)
            # Seed historical records on first observation, never replay a
            # vanilla/template history as new AP victories.
            index=TDM.RANK_IDS.index(rank)
            if state['baseline']and result=='SUCCESS'and index<=self.policy['maximum_rank']:
                state['wins'][index]=min(self.policy['victories_per_rank'],state['wins'][index]+1)
        state['seen']=sorted(seen);state['baseline']=True
        used=set(state['confirmed'])|set(state['pending']);earned=[]
        for row in self.locations:
            if row['code']in used:continue
            eligible=(row['value']<=state['wins'][row['rank']]if row['kind']=='tdm_victory'else row['value']<=state['peak'])
            # BronzeIII is the starting rank; announce it after actual TDM
            # score activity, rather than awarding it during slot bootstrap.
            if row['kind']=='tdm_rank'and row['rank']==0 and not state['peak']and not any(state['wins']):eligible=False
            if eligible:earned.append(row['code'])
        state['pending']=sorted(set(state['pending'])|set(earned))
        if self.policy['goal_rank']>=0 and state['peak']>=TDM.THRESHOLDS[self.policy['goal_rank']]:state['goal']=True
        self._store(state);return tuple(earned)

class TDMService:
    def __init__(self,directory,save_path,context,policy):
        self.save_path=Path(save_path);self.journal=TDMJournal(Path(directory)/'tdm_checks_outbox.json',context,policy)
        self.last_file=None;self.next_poll=0;self.last_send=None
    def _read(self):
        before=self.save_path.stat()
        if before.st_size>MAX_BYTES:raise ValueError('TDM native save size')
        root=read_brg_save(self.save_path).root;after=self.save_path.stat()
        if (before.st_mtime_ns,before.st_size)!=(after.st_mtime_ns,after.st_size):return None
        return snapshot(root)
    async def step(self,checked,now,send_msgs,goal_status):
        self.journal.confirm(checked)
        if now>=self.next_poll:
            self.next_poll=now+1
            stat=self.save_path.stat();signature=(stat.st_mtime_ns,stat.st_size)
            if signature!=self.last_file:
                observed=await asyncio.to_thread(self._read)
                if observed is not None:self.journal.observe(observed);self.last_file=signature
        state=self.journal.state
        if (state['pending']or state['goal'])and(self.last_send is None or now-self.last_send>=5):
            messages=[]
            if state['pending']:messages.append(dict(cmd='LocationChecks',locations=state['pending'][:256]))
            if state['goal']:messages.append(dict(cmd='StatusUpdate',status=goal_status))
            self.last_send=now;await send_msgs(messages)
        return 'active'
