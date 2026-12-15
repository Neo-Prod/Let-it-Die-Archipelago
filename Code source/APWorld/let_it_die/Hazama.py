"""Wednesday41-50 checks/goal metadata. No process, save or network access."""
import hashlib,json,pkgutil
from functools import lru_cache

OPTION_NAMES=frozenset(('tengoku_hater_checks','tengoku_hater_check_chance','tengoku_hater_pity'))
from .Tengoku import GOALS as TENGOKU_GOALS
GOALS=(10,20,30,40,51)+TENGOKU_GOALS
HATER_BASE=7950000
HATER_CAP=10000
DATA_HASH='80c1c22060a18a82c74a4fb891d6a57c9f3cc40fb9afd62e04fd70637e639008'

@lru_cache(maxsize=1)
def data():
 raw=pkgutil.get_data(__package__,'Hazama.json')
 if raw is None or hashlib.sha256(raw).hexdigest()!=DATA_HASH:raise ValueError('Hazama catalogue identity')
 value=json.loads(raw)
 if value['schema']!=1 or value['rotation']!='4HMA'or len(value['rooms'])!=32 or len(value['materials'])!=6:raise ValueError('Hazama catalogue schema')
 return value

def core_goal(goal):
 if type(goal)is not int or goal not in GOALS:raise ValueError('LET IT DIE goal')
 return 40 if goal>=51 else goal

def policy(options):
 if int(options.goal.tower_floor)<51:return None
 return validate_policy(dict(schema=1,quantity=int(options.tengoku_hater_checks.value),chance=int(options.tengoku_hater_check_chance.value),pity=bool(options.tengoku_hater_pity.value)))

def validate_policy(value):
 if type(value)is not dict or set(value)!={'schema','quantity','chance','pity'}or type(value['schema'])is not int or value['schema']!=1:raise ValueError('Hazama Hater policy schema')
 if type(value['quantity'])is not int or not 0<=value['quantity']<=HATER_CAP or type(value['chance'])is not int or not 1<=value['chance']<=100 or type(value['pity'])is not bool:raise ValueError('Hazama Hater policy range')
 return value

def hater_code(ordinal):
 if type(ordinal)is not int or not 1<=ordinal<=HATER_CAP:raise ValueError('Hazama Hater ordinal')
 return HATER_BASE+ordinal

def map_floor(floor,area):
 from .Tengoku import map_floor as tengoku_floor
 high=tengoku_floor(floor,area)
 if high:return high
 for row in data()['rooms']+[data()['goal']]:
  if (floor,area)==(row['floor_id'],row['area']):return row['floor']
 raise ValueError('Unknown Wednesday Hazama/goal map')
