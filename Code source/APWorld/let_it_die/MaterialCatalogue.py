"""Research material locations; ordinals remain stable across goals/options."""
from dataclasses import dataclass
from .MaterialIdentity import MATERIALS,BY_ID
from .MaterialNames import MATERIAL_NAMES
from .Hazama import GOALS

BASE=7360000
CAP=1000
DEFAULTS={'normal':10,'rare':2,'metal':1}
def integer(value,lo,hi):
    if type(value) is not int or not lo<=value<=hi:raise ValueError('integer range/type')
    return value
def eligible(goal,upper_resources=True):
    if type(goal) is not int or goal not in GOALS:raise ValueError('goal')
    bands=min(goal,51)//10;result=[]
    if goal>=101:
        common=6 if goal==101 else 7
        return tuple((ordinal,item,'metal'if family==7 else 'normal'if rank<=common else 'rare')
            for ordinal,(item,family,rank,faction)in enumerate(MATERIALS,1)
            if (family==7 and rank<=common)or(family!=7 and rank<=7))
    for ordinal,(item,family,rank,faction) in enumerate(MATERIALS,1):
        category=None
        if family==7 and rank<=min(bands,5 if upper_resources else 4):category='metal'
        elif family==6 and rank<=5:category='normal'
        elif family==6 and rank==6 and goal==51:category='rare'
        elif family<=5 and rank<=bands:category='normal'
        elif family<=5 and rank==bands+1:category='rare'
        if category:result.append((ordinal,item,category))
    return tuple(result)
@dataclass(frozen=True)
class MaterialCheck:
    code:int
    name:str
    kind:str='material'
    floor:int=0
    area:str=''
    tag:str=''
    version:int=0
    ordinal:int=0
    zone:int=0
def build(goal,normal=10,rare=2,metal=1,upper_resources=True):
    quantities=dict(normal=integer(normal,0,CAP),rare=integer(rare,0,CAP),metal=integer(metal,0,CAP));result=[]
    for material,item,category in eligible(goal,upper_resources):
        for index in range(1,quantities[category]+1):
            result.append(MaterialCheck(BASE+(material-1)*CAP+index,f'Material - {MATERIAL_NAMES[item]} #{index:04d}',tag=item,ordinal=index))
    return tuple(result)
