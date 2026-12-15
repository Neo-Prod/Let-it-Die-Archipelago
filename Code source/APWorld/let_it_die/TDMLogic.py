"""TDM accessibility reuses the established wearable-gear and six-stat logic."""
from dataclasses import dataclass
from . import TDM,Items

@dataclass(frozen=True)
class Requirement:
    name:str;weapon:int;armor:int;stats:int;skills:int;rage:int=0

class TDMLogic:
    def __init__(self,world):self.world=world;self.tower=world.tower_logic
    def ready(self,state,rank):
        tier,stats,skills=TDM.REQUIREMENTS[rank]
        return self.tower.rule(0)(state)and self.tower.requirement_ready(state,Requirement('TDM '+TDM.RANKS[rank],tier,tier,stats,skills))
    def can_check(self,state,check):
        # The first score band is the explicitly requested Coen3 entry route.
        if check['kind']=='tdm_score'and check['rank']==0:return self.tower.rule(0)(state)
        return self.ready(state,check['rank'])
    def validate_pool(self,config):
        if not config or not config['enabled']:return
        quantities=Items.get_equipment_quantities(self.world.options)
        for name,item in Items.STAT_ITEMS.items():
            key='luck'if item.stat_key=='luk'else item.stat_key
            quantities[name]=int(getattr(self.world.options,'progressive_'+key+'_quantity').value)
        quantities['Progressive Floor']=self.world.floor_policy.pool_count
        for item in self.world.multiworld.precollected_items.get(self.world.player,[]):quantities[item.name]=quantities.get(item.name,0)+1
        class Full:
            def count(_,name,player):return quantities.get(name,0)
            def has(_,name,player,count=1):return quantities.get(name,0)>=count
        if not self.ready(Full(),config['maximum_rank']):raise ValueError('LET IT DIE TDM '+TDM.RANKS[config['maximum_rank']]+': configured items cannot satisfy Universal prerequisites (six stats, wearable gear, skill slots and four Death Bag slots).')
