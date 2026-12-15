"""Map reachability, minimum boss routes, and goal-bounded farming bands."""
from BaseClasses import Region

def create_regions(world) -> None:
    catalogue = world.check_catalogue
    regions = {'Waiting Room': Region('Waiting Room', world.player, world.multiworld)}
    logic = world.tower_logic
    stages = [Region(f'Route {r.name}', world.player, world.multiworld) for r in logic.routes]
    regions['Waiting Room'].connect(stages[0])
    for index in range(1, len(stages)):
        stages[index - 1].connect(stages[index], rule=logic.rule(index - 1))
    if catalogue['goal_floor']>=51:
        regions[4]=Region('Tower 41-50',world.player,world.multiworld)
        stages[-1].connect(regions[4],rule=logic.rule(len(logic.routes)-1))
        previous=regions[4]
        for index,gate in enumerate(logic.upper_gates):
            end=logic.upper_gates[index+1].first_floor-1 if index+1<len(logic.upper_gates)else 51
            region=Region(f'Tower {gate.first_floor}-{end}',world.player,world.multiworld)
            regions['upper',gate.first_floor]=region
            previous.connect(region,rule=lambda state,floor=gate.first_floor:logic.upper_ready(state,floor))
            previous=region
    if catalogue['goal_floor']>=101:
        from .Tengoku import bands,band_name
        regions['Tengoku 51+']=Region('Tengoku 51+',world.player,world.multiworld)
        regions[logic.upper_region_key(51)].connect(regions['Tengoku 51+'],rule=lambda state:logic.upper_ready(state,51))
        previous=regions['Tengoku 51+']
        for gate in logic.tengoku_gates:
            key=('tengoku',gate.first_floor)
            regions[key]=Region(f'Tengoku {gate.first_floor}+',world.player,world.multiworld)
            previous.connect(regions[key],rule=lambda state,floor=gate.first_floor:logic.tengoku_ready(state,floor))
            previous=regions[key]
        for band in range(bands(catalogue['goal_floor'])):
            regions[5+band]=Region('Tengoku '+band_name(band),world.player,world.multiworld)
            regions[logic.tengoku_region_key(51+band*50)].connect(regions[5+band])
    for name in logic.maps:
        region = Region(name, world.player, world.multiworld)
        regions[name] = region
        floor = int(name.split('F', 1)[0])
        if floor>40:
            regions[logic.upper_region_key(floor)].connect(region,
                rule=lambda state,floor=floor:logic.upper_ready(state,floor))
            continue
        default = next(i for i, route in enumerate(logic.routes) if floor <= route.last_floor)
        for index, route in enumerate(logic.routes):
            if name in route.maps:
                stages[index].connect(region, name=f'{route.name}: path to {name}',
                    rule=lambda state, floor=floor: world.floor_policy.can_enter(state, world.player, floor))
        if name not in logic.routes[default].maps:
            stages[default].connect(region, name=f'{logic.routes[default].name}: other map {name}',
                rule=lambda state, floor=floor, default=default:
                    logic.ready(state, default) and world.floor_policy.can_enter(state, world.player, floor))
    for zone in range(min(catalogue['goal_floor'],40) // 10):
        region = Region(f'Tower {zone * 10 + 1:02d}-{zone * 10 + 10:02d}', world.player, world.multiworld)
        regions[zone] = region
        first = next(i for i, route in enumerate(logic.routes) if route.last_floor > zone * 10)
        stages[first].connect(region)
    world.multiworld.regions.extend(regions.values())
    world.multiworld.regions.extend(stages)
    for check in catalogue['checks']:
        parent = ((regions[logic.tengoku_region_key(check['floor'])]if catalogue['goal_floor']>=101 else regions[logic.upper_region_key(51)])
                  if check['kind']=='room_visit'and check['floor']>=51
                  else regions[check['zone']]if check['kind']=='tengoku_hater'or(check['kind']=='chest'and check['zone']>=5)
                  else regions[logic.map_keys[check['floor'], check['area']]]
                  if check['kind'] in ('room_visit', 'hater', 'miniboss') else regions['Waiting Room']
                  if (check['kind']=='tuber' and world.hater_catalogue_version>=3) or check['kind'] in ('chest','material','mastery')
                  else regions[check['zone']])
        parent.add_locations({check['name']: check['code']}, world.location_type)
    for shop in getattr(world, 'shop_locations', ()):
        parent=regions['Waiting Room'] if shop.kind=='momoka_kc' else regions[shop.room]
        parent.add_locations({shop.name:shop.code},world.location_type)
        if shop.kind=='momoka_kc' and shop.room!='Waiting Room':
            unlock=regions[shop.room]
            parent.locations[-1].access_rule=lambda state, unlock=unlock: unlock.can_reach(state)
    from . import TDM
    tdm_region=None
    if world.tdm_locations:
        tdm_region=Region('Tokyo Death Metro',world.player,world.multiworld)
        regions['Waiting Room'].connect(tdm_region,rule=logic.rule(0))
        world.multiworld.regions.append(tdm_region)
        for check in world.tdm_locations:tdm_region.add_locations({check['name']:check['code']},world.location_type)
    world.goal_location_name = f"{catalogue['goal_floor']}F - Reach Floor {catalogue['goal_floor']}"if catalogue['goal_floor']>=51 else f"{catalogue['goal_floor']}F - Defeat {catalogue['goal_name']}"
    parent = regions[logic.tengoku_region_key(catalogue['goal_floor'])]if catalogue['goal_floor']>=101 else regions[logic.upper_region_key(51)]if catalogue['goal_floor']>=51 else regions[logic.routes[-1].bosses[0]]
    if world.tdm_policy and world.tdm_policy['goal_rank']>=0:
        world.goal_location_name=TDM.goal_name(world.tdm_policy);parent=tdm_region
    goal = world.location_type(world.player, world.goal_location_name, None, parent)
    parent.locations.append(goal)
