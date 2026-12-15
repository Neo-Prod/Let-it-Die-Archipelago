"""Versioned normal Tengoku goals, per-band quotas and master-derived identities."""
import hashlib,json,pkgutil
from functools import lru_cache

GOALS=tuple(range(101,452,50))
OPTION_NAMES=frozenset(('tengokumon_hater_checks','tengokumon_red_chest_checks','tengokumon_silver_chest_checks','tengokumon_gold_chest_checks'))
CAP=1000
HATER_BASE=8100000
CHEST_BASE=8120000
VISIT_BASE=8150000
DATA_HASH='6f1eabaa74bbd82140cd0c88aa27e0e90beb5c81c6d6a56fe8cd0d16d2120a43'

@lru_cache(maxsize=1)
def data():
    raw=pkgutil.get_data(__package__,'Tengoku.json')
    if raw is None or hashlib.sha256(raw).hexdigest()!=DATA_HASH:raise ValueError('Tengoku catalogue identity')
    value=json.loads(raw)
    if value['schema']!=1 or len(value['maps'])!=401 or len(value['materials'])!=14:raise ValueError('Tengoku catalogue schema')
    return value

@lru_cache(maxsize=1)
def maps():return {(r['floor_id'],r['area']):r['floor']for r in data()['maps']}

def map_floor(floor,area):return maps().get((floor,area),0)

def bands(goal):
    if type(goal)is not int or goal not in GOALS:raise ValueError('Tengoku goal')
    return (goal-51)//50

def zone(floor):
    if type(floor)is not int or not 51<=floor<=450:raise ValueError('Tengoku farming floor')
    return 5+(floor-51)//50

def band_name(index):return f'{51+index*50}-{100+index*50}'

def validate_policy(value):
    if type(value)is not dict or set(value)!={'schema','hater','Red','Silver','Gold','chance','pity'}:raise ValueError('Tengoku policy fields')
    if type(value['schema'])is not int or value['schema']!=1:raise ValueError('Tengoku policy schema')
    if any(type(value[k])is not int or not 0<=value[k]<=CAP for k in ('hater','Red','Silver','Gold')):raise ValueError('Tengoku quotas')
    if type(value['chance'])is not int or not 1<=value['chance']<=100 or type(value['pity'])is not bool:raise ValueError('Tengoku chance/pity')
    return value

def policy(options):
    if int(options.goal.tower_floor)not in GOALS:return None
    return validate_policy(dict(schema=1,hater=int(options.tengokumon_hater_checks.value),
        **{color:int(getattr(options,'tengokumon_'+color.lower()+'_chest_checks').value)for color in ('Red','Silver','Gold')},
        chance=int(options.tengoku_hater_check_chance.value),pity=bool(options.tengoku_hater_pity.value)))

def checks(goal,config):
    config=validate_policy(config);result=[]
    for band in range(bands(goal)):
        label=band_name(band)
        for ordinal in range(1,config['hater']+1):
            result.append(dict(code=HATER_BASE+band*CAP+ordinal,name=f'Hater {label} #{ordinal:04d}',kind='tengoku_hater',zone=5+band,ordinal=ordinal))
        for color_index,color in enumerate(('Red','Silver','Gold')):
            for ordinal in range(1,config[color]+1):
                result.append(dict(code=CHEST_BASE+band*3*CAP+color_index*CAP+ordinal,name=f'{color} Chest {label} #{ordinal:04d}',kind='chest',tag=color,zone=5+band,ordinal=ordinal))
    return tuple(result)

def visits(goal):
    if type(goal)is not int or goal not in (51,)+GOALS:raise ValueError('Tengoku visit goal')
    return tuple(dict(code=VISIT_BASE+row['floor']-50,
        name=f"{row['floor']}F Tengokumon - Visit",kind='room_visit',
        floor=row['floor'],area=row['area'])for row in data()['maps']if row['floor']<=goal)
