"""Direct per-receipt gains. No game, save, process or network access."""
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

OPTION_NAME='progressive_stat_gains'
KEYS=('hp','stm','str','dex','vit','luck')
REMOVED_FIXED_GAINS=tuple('progressive_'+key+'_increase'for key in KEYS)
DEFAULTS=dict(hp=[30,50,100,400,800,1200,1000,1000,1000],
 stm=[3]*9,str=[4,5,6,8,9,12,20,20,20],dex=[4,5,6,8,9,12,20,20,20],
 vit=[3,3,4,4,4,4,8,8,8],luck=[1,1,1,1,2,2,2,3,3])
NATIVE_MARKER=b'LID_STAT_GAINS_v1\0'

def normalize(value):
    if type(value)is not dict:raise ValueError('Stat gains must be a dictionary')
    if not value:raise ValueError('progressive_stat_gains requires six rows of nine gains; an empty table is not allowed')
    if set(value)!=set(KEYS):raise ValueError('Stat gains require hp, stm, str, dex, vit and luck')
    result={}
    for key in KEYS:
        row=value[key]
        if type(row)not in (list,tuple)or len(row)!=9:raise ValueError('Each stat needs nine direct gains')
        rounded=[]
        for gain in row:
            if type(gain)not in (int,float):raise ValueError('Stat gain must be numeric')
            try:number=Decimal(str(gain))
            except InvalidOperation as exc:raise ValueError('Invalid stat gain')from exc
            maximum=100000 if key=='hp'else 10000
            if not number.is_finite()or not 0<=number<=maximum:raise ValueError('Stat gain out of range: '+key)
            rounded.append(int(number.to_integral_value(rounding=ROUND_HALF_UP)))
        result[key]=rounded
    return result

def from_options(options):
    values=normalize(getattr(options,OPTION_NAME).value)
    return tuple(tuple(values[key])for key in KEYS)

def packet(table):
    return {'schema':1,'gains':normalize({key:list(row)for key,row in zip(KEYS,table)})}

def from_slot(slot):
    policy=slot.get('stat_gains');tracker=slot.get('tracker',{})
    marker=tracker.get('stat_gains_schema')
    if type(marker)is not int or marker!=2:raise ValueError('Regenerate this run: mandatory stat gain tables require schema2')
    options=tracker.get('options')
    if type(options)is not dict or OPTION_NAME not in options:raise ValueError('Missing stat gain tracker option')
    if any(key in slot or key in options for key in REMOVED_FIXED_GAINS):raise ValueError('Obsolete fixed stat gain settings; regenerate this run')
    if type(policy)is not dict or set(policy)!={'schema','gains'}or type(policy['schema'])is not int or policy['schema']!=1:raise ValueError('Stat gain policy schema')
    values=normalize(policy['gains'])
    if values!=policy['gains']or values!=normalize(options[OPTION_NAME]):raise ValueError('Stat gain policy/options mismatch')
    return tuple(tuple(values[key])for key in KEYS)

def total(row,count):
    if type(count)is not int or not 0<=count<=44:raise ValueError('Stat gain receipt count')
    return sum(row[receipt//5]for receipt in range(1,count+1))

def result_fields(slot):
    table=from_slot(slot)
    # R352 native ABI requires these six integers. They are zero protocol padding,
    # never user options, slot fields or a fixed-gain fallback.
    return {'stat_gains_v1':','.join(str(v)for row in table for v in row),**{key:0 for key in REMOVED_FIXED_GAINS}}

def require_native(game_root,table):
    if table is None:raise ValueError('Stat gain table is required')
    from pathlib import Path
    path=Path(game_root)/'Binaries/Win64/Archipelago/LetItDieArchipelago.dll'
    if not path.is_file()or not 1024<=path.stat().st_size<=16*1024*1024 or NATIVE_MARKER not in path.read_bytes():
        raise RuntimeError('Install the matching direct-stat-gains DLL before connecting this run.')
