"""Candidate check delivery; no networking until the caller supplies send_msgs."""
import hashlib,json
from functools import cached_property
from . import TDM
from dataclasses import dataclass
from pathlib import Path
from . import CheckCatalogue,Locations,MasteryCatalogue
from .CheckWire import Context,Frame,SIZE
from .MaterialWire import decode_frame
from .MaterialOutbox import MaterialCheckOutbox
from .MaterialDispatch import record_frame
from .CheckInbox import MAX_BYTES,unique_object
from .CheckSessions import SlotSession
from .CheckOutbox import CheckOutbox,Location,Death
from .CheckStaleBatch import old_batch_received
from .MaterialCapabilityState import MaterialCapabilityState
from .ShopCatalogue import validate as validate_shops
from .BandOptionNames import band_options, option_names_schema

def canonical(value):return json.dumps(value,sort_keys=True,separators=(',',':'),allow_nan=False)
def id_set(values):
    if type(values) not in (set,frozenset,list,tuple):raise ValueError('location set type')
    if len(values)>50000:raise ValueError('location set capacity')
    for i in values:CheckCatalogue.integer(i,1,2**53-1)
    result=frozenset(values)
    if len(result)!=len(values):raise ValueError('duplicate location ID')
    return result
@dataclass(frozen=True)
class CheckConfig:
    goal:int
    chance:int
    locations:tuple
    ids:frozenset
    fingerprint:str
    pity:bool=False
    catalogue_version:int=1
    shop_offers:tuple=()
    tower_offers:tuple=()
    mastery_policy:object=None
    hazama_policy:object=None
    tengoku_policy:object=None
    tdm_policy:object=None

    @cached_property
    def tdm_ids(self):return frozenset(row['code']for row in TDM.checks(self.tdm_policy))

    @property
    def momoka_ids(self):return frozenset(offer.location for offer in self.shop_offers)
    @property
    def tower_shop_ids(self):return frozenset(offer.code for offer in self.tower_offers)
    @property
    def shop_ids(self):return self.momoka_ids|self.tower_shop_ids
    @property
    def all_ids(self):return self.ids|self.shop_ids|self.tdm_ids

def validate_catalogue(slot_data,checked,missing):
    if type(slot_data) is not dict:raise ValueError('slot data')
    tdm_policy=TDM.from_slot(slot_data);tdm_ids=frozenset(r['code']for r in TDM.checks(tdm_policy));tdm_count=len(tdm_ids)
    packet=slot_data.get('checks')
    tracker=slot_data.get('tracker',{})
    option_names_schema(tracker)
    if type(tracker) is not dict:raise ValueError('tracker catalogue metadata')
    visit_schema=tracker.get('tengoku_visit_schema',0)
    if type(visit_schema)is not int or visit_schema not in (0,1):raise ValueError('Unsupported Tengoku visit schema')
    version=tracker.get('catalogue_version',1)
    generation_schema=tracker.get('schema',1)
    if type(generation_schema) is not int or generation_schema not in (1,2):raise ValueError('unsupported tracker schema')
    if type(version) is not int or version not in (1,2,3,4,5):raise ValueError('unsupported catalogue version')
    keys={'schema','required_rotation','goal_floor','goal_name','tuber_checks_per_version','locations'}
    if version>=4:keys.add('chest_checks_per_band')
    if version>=5:keys.add('material_checks_per_type')
    if generation_schema>=2:keys.add('minimum_screamer_checks_per_band')
    packet_goal=packet.get('goal_floor')if type(packet)is dict else None
    if type(packet_goal)is int and packet_goal>=51:keys.add('hazama_haters')
    if type(packet_goal)is int and packet_goal>=101:keys.add('tengoku')
    if type(packet) is not dict or set(packet)!=keys:raise ValueError('check catalogue schema')
    if type(packet['schema']) is not int or packet['schema'] not in (1,2) or packet['required_rotation']!='4HMA':raise ValueError('unsupported catalogue/rotation')
    goal=CheckCatalogue.integer(packet['goal_floor'],10,451)
    from .Hazama import core_goal,validate_policy
    core_goal(goal)
    hazama=None
    if goal>=51:
        if type(tracker.get('hazama_schema'))is not int or tracker['hazama_schema']not in(1,2):raise ValueError('Goal51 requires Hazama schema1 or2')
        hazama=validate_policy(packet['hazama_haters'])
        opts=band_options(tracker)
        if (opts.get('tengoku_hater_checks'),opts.get('tengoku_hater_check_chance'),opts.get('tengoku_hater_pity'))!=(hazama['quantity'],hazama['chance'],int(hazama['pity'])):raise ValueError('Hazama options/catalogue mismatch')
    tengoku=None
    if goal>=101:
        from . import Tengoku
        if tracker.get('tengoku_schema')!=1 or type(tracker.get('tengoku_schema'))is not int:raise ValueError('Tengoku tracker schema')
        tengoku=Tengoku.validate_policy(packet['tengoku'])
        opts=band_options(tracker)
        if any(opts.get('tengokumon_'+k.lower()+'_chest_checks'if k!='hater'else 'tengokumon_hater_checks')!=tengoku[k]for k in ('hater','Red','Silver','Gold'))or(tengoku['chance'],tengoku['pity'])!=(hazama['chance'],hazama['pity']):raise ValueError('Tengoku option/catalogue mismatch')
    if type(slot_data.get('goal')) is not int or slot_data['goal']!=goal:raise ValueError('goal mismatch')
    item_count=CheckCatalogue.integer(slot_data.get('generated_item_count'),0,1000000)
    shop_offers,tower_offers=validate_shops(slot_data,goal)
    shop_ids=frozenset(offer.location for offer in shop_offers)|frozenset(offer.code for offer in tower_offers)
    shop_count=len(shop_offers)+len(tower_offers)
    chance=CheckCatalogue.integer(slot_data.get('screamer_check_chance'),1,100)
    pity=slot_data.get('screamer_pity',False)
    if type(pity) is not bool:raise ValueError('pity must be boolean')
    if packet['schema']==1 and pity:raise ValueError('legacy catalogue cannot enable pity')
    rows=[dict(name=name,code=data.code,category=data.category,zone=data.zone,game_id=data.game_id)
          for table in ((Locations.ROOM_VISIT_LOCATIONS,Locations.HATER_LOCATIONS,Locations.MINIBOSS_LOCATIONS) if packet['schema']==2 else (Locations.HATER_LOCATIONS,Locations.MINIBOSS_LOCATIONS)) for name,data in table.items()]
    # The server owns this run's catalogue. Old R43 runs omit this marker;
    # R45 generation writes version 2 to remove Forcemen Haters. Select the
    # matching definition BEFORE comparing, never guess from a failed match.
    if version>=5:
        material_options=tracker.get('options')
        if type(material_options) is not dict:raise ValueError('material tracker options required')
        names={'normal':'material_checks','rare':'rare_material_checks','metal':'faction_metal_checks'}
        values={key:CheckCatalogue.integer(material_options.get(name),0,1000) for key,name in names.items()}
        if values!=packet['material_checks_per_type']:raise ValueError('material option/catalogue mismatch')
    minimum=0
    if generation_schema>=2:
        minimum=CheckCatalogue.integer(packet['minimum_screamer_checks_per_band'],0,CheckCatalogue.SCREAMER_CAP)
        generation_options=tracker.get('options')
        if type(generation_options) is not dict or type(generation_options.get('minimum_screamer_checks_per_band')) is not int or generation_options['minimum_screamer_checks_per_band']!=minimum:raise ValueError('Screamer minimum option/catalogue mismatch')
    expected=CheckCatalogue.build(rows,goal,max(0,item_count-shop_count-tdm_count),packet['tuber_checks_per_version'],
        include_visits=packet['schema']==2,exclude_forcemen=version>=2,room_tubers=version>=3,
        chest_quotas=packet['chest_checks_per_band'] if version>=4 else None,
        material_quotas=packet['material_checks_per_type'] if version>=5 else None,
        minimum_screamer_checks_per_band=minimum,
        mastery_checks=MasteryCatalogue.checks(MasteryCatalogue.from_slot(slot_data)),
        hazama_quota=hazama['quantity']if hazama else 0,upper_resources=tracker.get('hazama_schema',0)>=2,tengoku_policy=tengoku,
        upper_visits=bool(visit_schema))
    if type(packet['locations']) is not list or len(packet['locations'])>50000:raise ValueError('catalogue capacity')
    if canonical(packet['locations'])!=canonical(expected['checks']) or packet['goal_name']!=expected['goal_name']:raise ValueError('catalogue differs from local definitions')
    for key,value in (('fixed_location_count',expected['fixed_count']+shop_count+tdm_count),('screamer_location_count',sum(expected['screamer_counts']))):
        if CheckCatalogue.integer(slot_data.get(key),0,50000)!=value:raise ValueError('catalogue count mismatch')
    names=Location.__dataclass_fields__
    locations=tuple(Location(**{k:v for k,v in check.items() if k in names}) for check in expected['checks'])
    ids=frozenset(loc.code for loc in locations);done=id_set(checked);todo=id_set(missing)
    if ids&shop_ids or (ids|shop_ids)&tdm_ids:raise ValueError('shop/combat/TDM location collision')
    if len(ids|shop_ids|tdm_ids)>50000:raise ValueError('combined check catalogue capacity')
    if done&todo or done|todo!=ids|shop_ids|tdm_ids:raise ValueError('server locations differ from active catalogue')
    descriptor={'checks':packet,'chance':chance}
    if tdm_policy and tdm_policy['enabled']:descriptor['tdm']=tdm_policy
    if packet['schema']==2:descriptor['pity']=pity
    if shop_offers:descriptor['shops']=slot_data['shops']
    if tower_offers:descriptor['tower_shops']=slot_data['tower_shops']
    fingerprint=hashlib.sha256(canonical(descriptor).encode()).hexdigest()
    return CheckConfig(goal,chance,locations,ids,fingerprint,pity,version,shop_offers,tower_offers,
                       MasteryCatalogue.from_slot(slot_data),hazama,tengoku,tdm_policy)

class CheckService:
    def __init__(self,directory,context:Context,config:CheckConfig):
        self.directory=Path(directory);self.context=context;self.config=config
        self.session=SlotSession(self.directory,context,config.catalogue_version)
        factory=MaterialCheckOutbox if config.catalogue_version==5 else CheckOutbox
        try:self.outbox=factory(self.directory/'death_checks_outbox.json',context.run.hex(),config.goal,config.ids,config.locations,config.chance,config.pity,**({'hazama_policy':config.hazama_policy,**({'tengoku_policy':config.tengoku_policy}if config.tengoku_policy is not None else {})}if factory is MaterialCheckOutbox else {}))
        except BaseException:self.session.close();raise
        try:self.material_capability=MaterialCapabilityState(self.directory,context,config) if config.catalogue_version==5 else None
        except BaseException:self.session.close();raise
        self.last_send=None;self.last_file=None
        from .MasteryPolicy import publish
        try:publish(self.directory,context,config.mastery_policy)
        except BaseException:self.session.close();raise
        # Optional travel UI is independent of item/check delivery. No visit
        # or existing saved equipment is used to invent arena completions.
        self.travel_error=None
        try:
            from .TengokuTravel import publish as publish_travel
            publish_travel(self.directory,context,config.goal)
        except (OSError,ValueError,ImportError)as error:
            self.travel_error=str(error)
    def _record(self,frame):
        return record_frame(self.outbox,frame) if self.config.catalogue_version==5 else self.outbox.record(frame.to_death(Death))
    def recover_old(self):
        paths=sorted(self.directory.glob('death_receipts_*.json'))
        if len(paths)>32:raise ValueError('session recovery capacity')
        recovered=0
        for path in paths:
            if path.name==f'death_receipts_{self.context.nonce.hex()}.json':continue
            if path.stat().st_size>MAX_BYTES:raise ValueError('old receipt size')
            raw=path.read_bytes()
            if len(raw)>MAX_BYTES:raise ValueError('old receipt size')
            data=json.loads(raw,object_pairs_hook=unique_object);pending=data['state']['raw']
            if not pending:continue
            frame=decode_frame(bytes.fromhex(next(iter(pending.values()))),self.config.catalogue_version);old=frame.context
            if path.name!=f'death_receipts_{old.nonce.hex()}.json':raise ValueError('old receipt filename/context')
            while True:
                count=self.session.drain_old(old,self._record)
                recovered+=count
                if count==0:break
        return recovered
    def confirm(self,checked):
        ids=id_set(checked)
        if not ids<=self.config.ids:raise ValueError('foreign server confirmation')
        if not ids<=set(self.outbox.state['confirmed']):self.outbox.server_confirmed(ids)
    def poll(self):
        if self.material_capability is not None:self.material_capability.poll()
        path=self.directory/'death_native_events.bin'
        try:stat=path.stat()
        except FileNotFoundError:stat=None
        if stat is not None:
            signature=(stat.st_mtime_ns,stat.st_size)
            if signature!=self.last_file:
                with path.open('rb') as f:batch=f.read(64*SIZE+1)
                if not old_batch_received(self.directory,self.context,batch,self.config.catalogue_version):
                    self.session.ingest(batch);self.session.publish_ack()
                self.last_file=signature
        # Also drains after a previous callback failure, even if file unchanged.
        return self.session.consume(self._record)
    async def publish(self,now,send_msgs,goal_status):
        packet=self.outbox.packet();goal=self.outbox.state['goal'] and not (self.config.tdm_policy and self.config.tdm_policy['goal_rank']>=0)
        if not packet and not goal:return False
        if self.last_send is not None and now-self.last_send<5:return False
        self.last_send=now
        messages=[]
        if packet:messages.append({'cmd':'LocationChecks','locations':packet['locations'][:256]})
        if goal:messages.append({'cmd':'StatusUpdate','status':goal_status})
        await send_msgs(messages)
        # Successful send never removes pending checks or makes a server ACK.
        return True
    def close(self):self.session.close()
