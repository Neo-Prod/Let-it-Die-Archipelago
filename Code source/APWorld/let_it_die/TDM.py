"""Versioned TDM goals, fixed rank boundaries and stable AP check identities."""
from bisect import bisect_right

SCHEMA=1
OPTION_NAMES=frozenset(('tdm_sanity','tdm_victory_checks_per_rank'))
RANKS=tuple(f'{league} {rank}'for league in ('Bronze','Silver','Gold','Platinum','Diamond')for rank in ('III','II','I'))
RANK_IDS=tuple(f'TDM_RANK_{league:02d}_{rank:02d}'for league in range(1,6)for rank in range(1,4))
THRESHOLDS=(0,200,400,800,1200,1600,2200,2800,3400,4200,5000,5800,6800,7800,8800)
GOALS={10001:2,10002:5,10003:8,10004:11,10005:14}
TOWER_CAPS={10:2,20:5,30:6,40:7,51:8,101:8,151:9,201:10,251:11,301:12,351:13,401:14,451:14}
INVERSE_CAPS={goal:max(floor for floor,rank in TOWER_CAPS.items()if rank==target)for goal,target in GOALS.items()}
VICTORY_CAP=1000
SCORE_BASE=8300000;RANK_BASE=8310000;VICTORY_BASE=8320000
REQUIREMENTS=((1,20,1),(1,30,1),(2,40,1),(2,50,1),(3,70,2),(3,90,2),(4,110,3),(5,140,4),(6,170,5),(6,200,6),(7,210,7),(8,220,8),(9,230,8),(9,240,9),(9,250,9))

def integer(value,lo,hi):
    if type(value)is not int or not lo<=value<=hi:raise ValueError('Invalid TDM integer')
    return value

def tower_goal(selected):
    if type(selected)is not int:raise ValueError('Invalid TDM/tower goal')
    if selected in GOALS:return INVERSE_CAPS[selected]
    if selected not in TOWER_CAPS:raise ValueError('Unknown TDM/tower goal')
    return selected

def policy(selected,enabled,victories):
    tower=tower_goal(selected);integer(victories,0,VICTORY_CAP)
    if type(enabled)is not bool:raise ValueError('TDM sanity must be boolean')
    return dict(schema=SCHEMA,enabled=enabled or selected in GOALS,selected_goal=selected,
                tower_goal=tower,maximum_rank=GOALS.get(selected,TOWER_CAPS[tower]),
                goal_rank=GOALS.get(selected,-1),victories_per_rank=victories,thresholds=list(THRESHOLDS))

def from_options(options):return policy(options.goal.value,bool(options.tdm_sanity.value),options.tdm_victory_checks_per_rank.value)

def from_slot(slot):
    tracker=slot.get('tracker',{});schema=tracker.get('tdm_schema',0)
    if type(schema)is not int or schema not in (0,SCHEMA):raise ValueError('Unsupported TDM tracker schema')
    if not schema:
        if 'tdm'in slot:raise ValueError('TDM policy requires tracker schema')
        return None
    options=tracker.get('options',{})
    selected=options.get('goal');toggle=options.get('tdm_sanity');quota=options.get('tdm_victory_checks_per_rank')
    integer(toggle,0,1);expected=policy(selected,bool(toggle),quota)
    actual=slot.get('tdm')
    if type(actual)is not dict or set(actual)!=set(expected):raise ValueError('TDM slot policy fields')
    if type(actual['enabled'])is not bool or any(type(actual[name])is not int for name in ('schema','selected_goal','tower_goal','maximum_rank','goal_rank','victories_per_rank')):raise ValueError('TDM slot policy types')
    if type(actual['thresholds'])is not list or any(type(n)is not int for n in actual['thresholds']):raise ValueError('TDM score boundaries')
    if actual!=expected or slot.get('goal')!=expected['tower_goal']:raise ValueError('TDM slot policy differs from generation options')
    return expected

def checks(config):
    if not config or not config['enabled']:return ()
    cap=config['maximum_rank'];result=[]
    for score in range(10,THRESHOLDS[cap]+1,10):
        result.append(dict(code=SCORE_BASE+score//10,name=f'TDM - Reach {score} Points',kind='tdm_score',rank=bisect_right(THRESHOLDS,score)-1,value=score))
    for rank in range(cap+1):
        if rank!=config['goal_rank']:result.append(dict(code=RANK_BASE+rank,name='TDM - Reach '+RANKS[rank],kind='tdm_rank',rank=rank,value=THRESHOLDS[rank]))
        for ordinal in range(1,config['victories_per_rank']+1):
            result.append(dict(code=VICTORY_BASE+rank*VICTORY_CAP+ordinal,name=f'TDM - Defeat {RANKS[rank]} Base #{ordinal:04d}',kind='tdm_victory',rank=rank,value=ordinal))
    return tuple(result)

def all_checks():return checks(policy(451,True,VICTORY_CAP))

def goal_name(config):return 'TDM - Reach '+RANKS[config['goal_rank']]

