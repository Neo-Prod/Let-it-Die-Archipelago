"""Generated research identity table; ordinals are material types, not locations."""
MATERIALS=(
    ('ITMT_ALUMI_1',1,1,0),
    ('ITMT_ALUMI_2',1,2,0),
    ('ITMT_ALUMI_3',1,3,0),
    ('ITMT_ALUMI_4',1,4,0),
    ('ITMT_ALUMI_5',1,5,0),
    ('ITMT_COPPER_1',2,1,0),
    ('ITMT_COPPER_2',2,2,0),
    ('ITMT_COPPER_3',2,3,0),
    ('ITMT_COPPER_4',2,4,0),
    ('ITMT_COPPER_5',2,5,0),
    ('ITMT_FIBER_1',6,1,0),
    ('ITMT_FIBER_2',6,2,0),
    ('ITMT_FIBER_3',6,3,0),
    ('ITMT_FIBER_4',6,4,0),
    ('ITMT_FIBER_5',6,5,0),
    ('ITMT_IRON_1',3,1,0),
    ('ITMT_IRON_2',3,2,0),
    ('ITMT_IRON_3',3,3,0),
    ('ITMT_IRON_4',3,4,0),
    ('ITMT_IRON_5',3,5,0),
    ('ITMT_OIL_1',5,1,0),
    ('ITMT_OIL_2',5,2,0),
    ('ITMT_OIL_3',5,3,0),
    ('ITMT_OIL_4',5,4,0),
    ('ITMT_OIL_5',5,5,0),
    ('ITMT_STONE_DIY_1',7,1,1),
    ('ITMT_STONE_DIY_2',7,2,1),
    ('ITMT_STONE_DIY_3',7,3,1),
    ('ITMT_STONE_DIY_4',7,4,1),
    ('ITMT_STONE_FAN_1',7,1,3),
    ('ITMT_STONE_FAN_2',7,2,3),
    ('ITMT_STONE_FAN_3',7,3,3),
    ('ITMT_STONE_FAN_4',7,4,3),
    ('ITMT_STONE_MIL_1',7,1,2),
    ('ITMT_STONE_MIL_2',7,2,2),
    ('ITMT_STONE_MIL_3',7,3,2),
    ('ITMT_STONE_MIL_4',7,4,2),
    ('ITMT_STONE_SPO_1',7,1,4),
    ('ITMT_STONE_SPO_2',7,2,4),
    ('ITMT_STONE_SPO_3',7,3,4),
    ('ITMT_STONE_SPO_4',7,4,4),
    ('ITMT_WOOD_1',4,1,0),
    ('ITMT_WOOD_2',4,2,0),
    ('ITMT_WOOD_3',4,3,0),
    ('ITMT_WOOD_4',4,4,0),
    ('ITMT_WOOD_5',4,5,0),
)
# Preserve all46 legacy ordinals; new supported materials are append-only.
from .Hazama import data as _hazama_data
MATERIALS += tuple((r['item'],r['family'],r['rank'],r['faction'])for r in _hazama_data()['materials'])
from .UpperResources import data as _upper_resource_data
MATERIALS += tuple((r['item'],r['family'],r['rank'],r['faction'])for r in _upper_resource_data()['metals'])

from .Tengoku import data as _tengoku_data
MATERIALS += tuple((r['item'],r['family'],r['rank'],r['faction'])for r in _tengoku_data()['materials'])
BY_ID={v[0]:i+1 for i,v in enumerate(MATERIALS)}
