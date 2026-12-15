"""User-reviewed Universal.txt routes and generation/UT reachability.

Numbers refer to EquipmentTiers, never receipt indices or native star rarity.
This module has no game/process, transport, or save access.
"""
from dataclasses import dataclass, replace

from . import Items
from .BandOptionNames import band_options, option_names_schema, option_names_for_slot
from .ArmorSets import SETS
from .EquipmentProgression import stages_for, option_steps, EquipmentStage
from .EquipmentPool import _catalogue
from .FloorProgression import OPTION_NAMES as FLOOR_OPTION_NAMES
from .MasteryCatalogue import OPTION_NAMES as MASTERY_OPTION_NAMES
from .Hazama import OPTION_NAMES as HAZAMA_OPTION_NAMES
from .Tengoku import OPTION_NAMES as TENGOKU_OPTION_NAMES,GOALS as TENGOKU_GOALS


@dataclass(frozen=True)
class Route:
    name: str
    maps: tuple[str, ...]
    bosses: tuple[str, ...]
    weapon: int
    armor: int
    stats: int
    skills: int = 0
    rage: int = 0

    @property
    def last_floor(self):
        return max(int(name.split('F', 1)[0]) for name in self.maps)


# Canonical map labels from ROOM_VISIT_LOCATIONS. Aliases in Universal.txt:
# 10F "Jackson" = Max Sharp; Hachiyama/Hachiyanma, Sumikyo/Sumikiyo,
# Katsumi/Katsuma, Ntanda/Nitanda. Slashes describe alternative branches.
ROUTES = (
    Route('03F Coen', ('1F IKEGARA', '2F IMOKAWA-CHO', '3F TAMATA'),
          ('3F TAMATA',), 1, 0, 5),
    Route('06F Jin-Die', ('4F TAGAHARA', '5F JOTEN-JIMA', '6F MOKA-MAGOME'),
          ('6F MOKA-MAGOME',), 1, 1, 10),
    Route('10F Max Sharp', ('7F DANEDA', '8F META-KOYA', '9F NASHIYOGUCHI', '10F OMENO-SOTO'),
          ('10F OMENO-SOTO',), 2, 2, 15),
    Route('11F Goto-9', ('11F MAKA-TSUTSUMI', '12F SEYANE', '13F MOMOHARA', '12F UKONGAOKA'),
          ('11F MAKA-TSUTSUMI',), 2, 2, 20),
    Route('16F Jin-Die', ('13F KAMOTO', '14F YAMADAI', '15F USOGAYA', '16F KAGA'),
          ('16F KAGA',), 2, 2, 25),
    Route('20F Jackson', ('17F KINUTAMIN', '18F TEMO-UMA', '19F DAIDA', '20F NORA', '19F CHITOSE-MEI', '20F HACHIYANMA'),
          ('20F HACHIYANMA',), 3, 3, 35),
    Route('23F Goto-9', ('21F AKAMI', '22F KAWABE', '23F ECHIZEN-JIMA'),
          ('23F ECHIZEN-JIMA',), 3, 3, 45),
    Route('26F Coen and Jin-Die', ('24F SUMIKIYO', '24F AGASU', '25F KANIE', '26F SHIMEMENO', '26F OSHIMI'),
          ('26F OSHIMI', '26F SHIMEMENO'), 3, 3, 60),
    Route('30F Crowley', ('27F SHINKO-BASHI', '28F HYAKUDA', '28F HYAKKOKU', '29F HASHIDAKA', '30F SAIGETSU'),
          ('30F SAIGETSU',), 4, 4, 80),
    Route('32F U-10', ('31F OBARA', '32F OSUKI', '31F KOI', '32F KATSUMA'),
          ('32F KATSUMA',), 4, 4, 100),
    Route('34F Coen', ('33F UCHINOBU', '34F NITANDA'),
          ('34F NITANDA',), 4, 4, 110),
    Route('36F Goto-9', ('35F SHINA-YAMA', '36F ITANODAI'),
          ('36F ITANODAI',), 4, 4, 120),
    Route('38F Jin-Die', ('37F HIROMATSU', '38F YATAKA-CHO', '37F MITSUBA', '38F EBATA'),
          ('38F EBATA',), 4, 4, 130),
    Route('40F Taro Gunkanyama', ('39F HARATSUKA', '40F FUTAGI'),
          ('40F FUTAGI',), 5, 5, 150),
)
GOAL_ROUTE = {10: 2, 20: 5, 30: 8, 40: 13,51:13,**{g:13 for g in TENGOKU_GOALS}}

# Earlier markers retain the rules used to place their items.
LEGACY_ROUTES = ROUTES
PREVIOUS_ROUTES = tuple(replace(route, stats=stats, skills=skills, rage=rage)
               for route, stats, skills, rage in zip(LEGACY_ROUTES,
                   (5, 10, 20, 25, 30, 40, 50, 70, 80, 95, 100, 130, 135, 150),
                   (0, 0, 1, 1, 1, 2, 2, 2, 3, 3, 3, 3, 3, 4),
                   (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2)))

ROUTES = tuple(replace(route, stats=stats)
               for route,stats in zip(PREVIOUS_ROUTES,
                   (5,10,20,40,65,80,90,100,110,115,120,125,130,140)))
BASE_STAT_ITEMS = tuple('Progressive '+name for name in ('HP','STM','STR','DEX','VIT','Luck'))

@dataclass(frozen=True)
class FloorGate:
    first_floor:int
    weapon:int
    armor:int
    stats:int
    skills:int
    rage:int

    @property
    def name(self):
        return f'{self.first_floor}F+ gate'

UPPER_GATES = (FloorGate(42,5,5,150,5,2),
               FloorGate(46,6,6,160,5,2),
               FloorGate(50,6,6,170,5,2))


# Content/Universal.txt: new runs only; old UT passthrough keeps its old rules.
TENGOKU_GATES = (FloorGate(100,6,6,180,6,3),
                 FloorGate(150,6,6,190,6,3),
                 FloorGate(200,7,7,200,7,3),
                 FloorGate(250,8,8,210,8,3),
                 FloorGate(300,9,9,230,9,3),
                 FloorGate(350,9,9,240,9,3),
                 FloorGate(400,9,9,250,9,3))


class TowerLogic:
    def __init__(self, world):
        from .Locations import ROOM_VISIT_LOCATIONS
        self.world = world
        self.player = world.player
        self.modern = bool(world.boss_logic_schema)
        self.six_stats = world.boss_logic_schema >= 2
        self.stat_items = BASE_STAT_ITEMS if self.six_stats else tuple(Items.STAT_ITEMS)
        self.grouped = bool(world.options.group_armor_sets.value)
        version_routes=ROUTES if self.six_stats else PREVIOUS_ROUTES if self.modern else LEGACY_ROUTES
        self.routes = version_routes[:GOAL_ROUTE[int(world.options.goal.tower_floor)] + 1]
        self.upper_gates=UPPER_GATES if self.six_stats and int(world.options.goal.tower_floor)>=51 else ()
        self.tengoku_gates=tuple(gate for gate in TENGOKU_GATES
            if gate.first_floor<=int(world.options.goal.tower_floor))if getattr(world,'tengoku_logic_schema',0)else ()
        self.maps = {name.removesuffix(' - Visit'): data for name, data in ROOM_VISIT_LOCATIONS.items()
                     if int(name.split('F', 1)[0]) <= world.check_catalogue['goal_floor']}
        self.map_keys = {}
        for name, data in self.maps.items():
            floor = int(name.split('F', 1)[0])
            self.map_keys[floor, data.game_id.split('|')[1]] = name
        self.boss_routes = {}
        for index, route in enumerate(self.routes):
            for name in route.maps:
                if name not in self.maps:
                    raise ValueError(f'Unknown LET IT DIE logic map: {name}')
            for name in route.bosses:
                self.boss_routes[name] = index

        quantities = Items.get_equipment_quantities(world.options)
        legacy_equipment = bool(getattr(world.options, "_legacy_equipment", False))
        tiers = _catalogue(legacy_equipment)
        def stage_list(name):
            if legacy_equipment:
                entry = tiers[name]
                return tuple(EquipmentStage(t, p, 1, 0) for t, p in zip(entry.get("tiers", []), entry.get("game_ids", [])))
            return stages_for(name, option_steps(world.options))
        # Each tuple is (item name, received copies, slots granted, actual tier).
        self.equipment = []
        for name, item in Items.EQUIPMENT_ITEMS.items():
            count = quantities.get(name, 0)
            if not count:
                continue
            game_id = item.game_ids[0]
            slot = ('weapon' if game_id.startswith('PT_ARM_') else
                    next((slot for token, slot in (('_HEAD_', 'head'), ('_TOPS_', 'body'), ('_BTM_', 'legs'))
                          if token in game_id), None))
            if slot is None:
                raise ValueError(f'Unclassified equipment slot: {name}')
            for copies, stage in enumerate(stage_list(name)[:count], 1):
                self.equipment.append((name, copies, (slot,), stage.tier))
        for spec in SETS:
            count = quantities.get(spec['name'], 0)
            for copies, stage in enumerate(stage_list(spec['members'][0])[:count], 1):
                self.equipment.append((spec['name'], copies, ('head', 'body', 'legs'), stage.tier))
        self.alternatives = {}
        for tier in range(1, 10):
            for slot in ('weapon', 'head', 'body', 'legs', 'set'):
                best = {}
                for name, copies, slots, actual in self.equipment:
                    if (slot in slots or (slot == 'set' and len(slots) == 3)) and actual >= tier:
                        best[name] = min(copies, best.get(name, copies))
                self.alternatives[tier, slot] = tuple(best.items())
        if self.modern:
            from .BossEquipment import BossEquipment
            self.wearable = BossEquipment(world)

    def has_slot(self, state, tier, slot):
        if self.modern:
            return self.wearable.has_slot(state, tier, slot)
        return any(state.has(name, self.player, copies)
                   for name, copies in self.alternatives[tier, slot])

    def capacity(self, state, key, label):
        value = lambda name: int(getattr(self.world.options, name).value)
        return value('starting_' + key) + min(state.count('Progressive ' + label, self.player),
            value('progressive_' + key + '_quantity')) * value('progressive_' + key + '_increase')

    def ready(self, state, index):
        return self.requirement_ready(state,self.routes[index])

    def requirement_ready(self,state,route):
        return (sum(state.count(name, self.player) for name in self.stat_items) >= route.stats
                and (not self.modern or (
                    self.capacity(state, 'death_bag', 'Death Bag') >= (4 if route.armor else 1)
                    and self.capacity(state, 'skill_slots', 'Skill Slots') >= route.skills
                    and self.capacity(state, 'rage_gauge', 'Rage Gauge') >= route.rage))
                and self.has_slot(state, route.weapon, 'weapon')
                and (not route.armor or (self.has_slot(state, route.armor, 'set') if self.grouped else
                     all(self.has_slot(state, route.armor, slot) for slot in ('head', 'body', 'legs')))))

    def upper_ready(self,state,floor):
        if int(self.world.options.goal.tower_floor)<51 or not 41<=floor<=51:return False
        return (self.ready(state,len(self.routes)-1)
                and (floor < 42 or self.world.floor_policy.entry_ready(state, self.player))
                and all(self.requirement_ready(state,gate)
                        for gate in self.upper_gates if floor>=gate.first_floor))

    def tengoku_ready(self,state,floor):
        return (51<=floor<=int(self.world.options.goal.tower_floor) and self.upper_ready(state,51)
                and all(self.requirement_ready(state,gate)
                        for gate in self.tengoku_gates if floor>=gate.first_floor))

    def tengoku_region_key(self,floor):
        return next((('tengoku',gate.first_floor)for gate in reversed(self.tengoku_gates)
                     if floor>=gate.first_floor),'Tengoku 51+')

    def upper_region_key(self,floor):
        return next((('upper',gate.first_floor)for gate in reversed(self.upper_gates)
                     if floor>=gate.first_floor),4)

    def rule(self, index):
        # A later requirement implies all preceding ones (monotonic minima).
        floor = max(int(room.split('F', 1)[0]) for room in self.routes[index].bosses)
        return lambda state: self.ready(state, index) and self.world.floor_policy.can_enter(state, self.player, floor)

    def validate_pool(self):
        requirements=self.routes+self.upper_gates+self.tengoku_gates
        required = requirements[-1]
        option_names = ('hp', 'stm', 'str', 'dex', 'vit', 'luck')
        if not self.six_stats:option_names+=('death_bag','skill_slots','rage_gauge')
        total = sum(int(getattr(self.world.options, f'progressive_{name}_quantity').value) for name in option_names)
        total += sum(item.name in self.stat_items
                     for item in self.world.multiworld.precollected_items.get(self.player, []))
        if total < required.stats:
            raise ValueError(f'LET IT DIE {required.name} needs {required.stats} character progressives; YAML provides {total}.')
        needed = [('weapon', required.weapon)]
        if required.armor:
            needed.extend((slot, required.armor) for slot in (('set',) if self.grouped else ('head', 'body', 'legs')))
        for slot, tier in needed:
            if not self.alternatives[tier, slot]:
                raise ValueError(f'LET IT DIE {required.name} needs a tier {tier}+ {slot}; faction/tier options exclude all candidates.')
        if self.modern:
            quantities = Items.get_equipment_quantities(self.world.options)
            for name, item in Items.STAT_ITEMS.items():
                key = 'luck' if item.stat_key == 'luk' else item.stat_key
                quantities[name] = int(getattr(self.world.options, f'progressive_{key}_quantity').value)
            for item in self.world.multiworld.precollected_items.get(self.player, []):
                quantities[item.name] = quantities.get(item.name, 0) + 1
            class FullPool:
                def count(_, name, player): return quantities.get(name, 0)
                def has(_, name, player, count=1): return quantities.get(name, 0) >= count
            full = FullPool()
            for route in requirements:
                if not self.requirement_ready(full, route):
                    raise ValueError(f'LET IT DIE {route.name}: configured pool cannot satisfy boss prerequisites '
                        f'({route.stats} character progressives, tier {route.weapon}+ wearable weapon, '
                        f'tier {route.armor}+ wearable armor when required, '
                        f'{4 if route.armor else 1} Death Bag slots, {route.skills} skill slots, '
                        f'{route.rage} Rage Gauge). Check starting stats, progressive gains/quantities and equipment filters.')


MATERIAL_OPTION_NAMES = frozenset(('material_checks','rare_material_checks','faction_metal_checks'))

CHEST_OPTION_NAMES = frozenset(('red_chest_checks','silver_chest_checks','gold_chest_checks'))


from .Fillers import NEW_OPTION_NAMES


def restore_tracker_options(world):
    payload = getattr(world.multiworld, 're_gen_passthrough', {}).get(world.game)
    if payload is None:
        return
    tracker = payload.get('tracker', {})
    world.tdm_schema=tracker.get('tdm_schema',0)
    if type(world.tdm_schema)is not int or world.tdm_schema not in (0,1):raise ValueError('Unsupported TDM tracker schema')
    world.band_option_names_schema=option_names_schema(tracker)
    schema = tracker.get('schema')
    if type(schema) is not int or schema not in (1, 2):
        raise ValueError('LET IT DIE Universal Tracker requires tracker schema 1 or 2.')
    world.generation_schema = schema
    hazama_schema=tracker.get('hazama_schema',0)
    if type(hazama_schema)is not int or hazama_schema not in (0,1,2):raise ValueError('Unsupported Hazama tracker schema')
    world.hazama_schema=hazama_schema
    tengoku_schema=tracker.get('tengoku_schema',0)
    if type(tengoku_schema)is not int or tengoku_schema not in (0,1):raise ValueError('Unsupported Tengoku schema')
    world.tengoku_schema=tengoku_schema
    tengoku_logic_schema=tracker.get('tengoku_logic_schema',0)
    if type(tengoku_logic_schema)is not int or tengoku_logic_schema not in (0,1):raise ValueError('Unsupported Tengoku logic schema')
    if tengoku_logic_schema and not tengoku_schema:raise ValueError('Tengoku gates require Tengoku schema1')
    world.tengoku_logic_schema=tengoku_logic_schema
    visit_schema=tracker.get('tengoku_visit_schema',0)
    if type(visit_schema)is not int or visit_schema not in (0,1):raise ValueError('Unsupported Tengoku visit schema')
    world.tengoku_visit_schema=visit_schema
    stat_gains_schema=tracker.get('stat_gains_schema',0)
    if type(stat_gains_schema)is not int or stat_gains_schema!=2:raise ValueError('Regenerate this run: mandatory stat gain tables require schema2')
    world.stat_gains_schema=stat_gains_schema
    boss_schema = tracker.get('boss_logic_schema', 0)
    if type(boss_schema) is not int or boss_schema not in (0, 1, 2):
        raise ValueError('Unsupported boss prerequisite tracker schema.')
    world.boss_logic_schema = boss_schema
    version = tracker.get('catalogue_version', 1)
    if type(version) is not int or version not in (1, 2, 3, 4, 5):
        raise ValueError('Unsupported LET IT DIE tracker catalogue version.')
    world.hater_catalogue_version = version
    equipment_schema = tracker.get('equipment_progression_schema', 0)
    if type(equipment_schema) is not int or equipment_schema not in (0, 2):
        raise ValueError('Unsupported tracker equipment progression schema')
    world.options._legacy_equipment = equipment_schema == 0
    floor_schema = tracker.get('floor_progression_schema', 0)
    if type(floor_schema) is not int or floor_schema not in (0, 1, 2):
        raise ValueError('Unsupported tracker Floor progression schema')
    world.floor_schema = floor_schema
    mastery_schema=tracker.get('mastery_schema',0)
    if type(mastery_schema)is not int or mastery_schema not in (0,1):raise ValueError('Unsupported mastery tracker schema')
    world.mastery_schema=mastery_schema
    options = band_options(tracker)
    shop_version = tracker.get('shopsanity_version', 0)
    if type(shop_version) is not int or shop_version not in (0,1):
        raise ValueError('Unsupported ShopSanity tracker version.')
    world.shop_schema = shop_version
    names = world.options_dataclass.__annotations__
    expected = set(names) - (CHEST_OPTION_NAMES if version < 4 else set()) - (MATERIAL_OPTION_NAMES if version < 5 else set())
    if not world.tdm_schema:
        from .TDM import OPTION_NAMES as TDM_OPTION_NAMES
        expected-=TDM_OPTION_NAMES
    if not hazama_schema:expected-=HAZAMA_OPTION_NAMES
    if not tengoku_schema:expected-=TENGOKU_OPTION_NAMES
    if not mastery_schema:expected -= MASTERY_OPTION_NAMES
    if not floor_schema:
        expected -= FLOOR_OPTION_NAMES
    if equipment_schema == 0:
        expected.discard('equipment_upgrade_steps')
    if not shop_version:
        expected.discard('shop_sanity')
    if schema < 2:
        expected -= NEW_OPTION_NAMES
    if not isinstance(options, dict) or set(options) != expected:
        raise ValueError('LET IT DIE tracker generation options are incomplete.')
    for name in names:
        option = getattr(world.options, name)
        setattr(world.options, name, type(option).from_any(options[name] if name in expected else (1 if name in ('mastery_xp_multiplier','mastery_checks','tengoku_hater_check_chance') else 0)))
    if world.options.goal.tower_floor>=101 and not tengoku_schema:raise ValueError('Upper goals require Tengoku schema1')
    if world.options.goal.tower_floor>=51 and not hazama_schema:raise ValueError('Goal51 requires Hazama schema1')


def tracker_slot_data(world):
    return {**({'tdm_schema':1}if world.tdm_schema else {}),
            **({'band_option_names_schema':1}if world.band_option_names_schema else {}),
            **({'tengoku_logic_schema':1}if world.tengoku_logic_schema else {}),
            **({'tengoku_visit_schema':1}if world.tengoku_visit_schema else {}),
            **({'tengoku_schema':1}if world.tengoku_schema else {}),'schema': world.generation_schema, 'catalogue_version': world.hater_catalogue_version,
            **({'hazama_schema':world.hazama_schema}if world.hazama_schema else {}),
            'stat_gains_schema':2,
            **({'boss_logic_schema': world.boss_logic_schema} if world.boss_logic_schema else {}),
            **({'shopsanity_version':1} if world.shop_schema else {}),
            **({'floor_progression_schema':world.floor_schema} if world.floor_schema else {}),
            **({'mastery_schema':1} if world.mastery_schema else {}),
            **({} if getattr(world.options, '_legacy_equipment', False) else {'equipment_progression_schema':2}),
            'options': option_names_for_slot({name: getattr(world.options, name).value
                                  for name in world.options_dataclass.__annotations__
                                  if (world.hater_catalogue_version >= 4 or name not in CHEST_OPTION_NAMES)
                                  and (world.floor_schema or name not in FLOOR_OPTION_NAMES)
                                  and (world.mastery_schema or name not in MASTERY_OPTION_NAMES)
                                  and (world.hazama_schema or name not in HAZAMA_OPTION_NAMES)
                                  and (world.tengoku_schema or name not in TENGOKU_OPTION_NAMES)
                                  and (world.hater_catalogue_version >= 5 or name not in MATERIAL_OPTION_NAMES)
                                  and (world.shop_schema or name!='shop_sanity')
                                  and (not getattr(world.options, '_legacy_equipment', False) or name!='equipment_upgrade_steps')
                                  and (world.tdm_schema or name not in ('tdm_sanity','tdm_victory_checks_per_rank'))
                                  and (world.generation_schema >= 2 or name not in NEW_OPTION_NAMES)},world.band_option_names_schema)}
