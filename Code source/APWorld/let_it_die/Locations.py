"""LET IT DIE Archipelago location definitions.

Generated from the user's current LET IT DIE Offline masters.db.
Scope: frozen 4HMA layout, 1F-40F.
"""

from dataclasses import dataclass
from typing import Dict

from BaseClasses import Location
from .ScreamerIds import SCREAMER_BASE, SCREAMER_CAP, screamer_code

GAME_NAME = "LET IT DIE"
FIXED_LOCATION_COUNT = 574
MAX_SCREAMER_CHECKS_PER_ZONE = SCREAMER_CAP

@dataclass(frozen=True)
class LetItDieLocationData:
    code: int
    category: str
    zone: str
    game_id: str

class LetItDieLocation(Location):
    game = GAME_NAME

ROOM_VISIT_LOCATIONS = {
    '1F IKEGARA - Visit': LetItDieLocationData(7200001, 'room_visit', '01-10', 'MET_FLR_01|MET_AREA_010'),
    '2F IMOKAWA-CHO - Visit': LetItDieLocationData(7200002, 'room_visit', '01-10', 'MET_FLR_02|MET_AREA_020'),
    '2F WANOKI - Visit': LetItDieLocationData(7200003, 'room_visit', '01-10', 'MET_FLR_02|MET_AREA_022'),
    '3F TAMATA - Visit': LetItDieLocationData(7200004, 'room_visit', '01-10', 'MET_FLR_03|MET_AREA_031'),
    '3F KAMI-IKEDOI - Visit': LetItDieLocationData(7200005, 'room_visit', '01-10', 'MET_FLR_03|MET_AREA_032'),
    '3F OMOKI - Visit': LetItDieLocationData(7200006, 'room_visit', '01-10', 'MET_FLR_03|MET_AREA_V030'),
    '4F TAGAHARA - Visit': LetItDieLocationData(7200007, 'room_visit', '01-10', 'MET_FLR_04|MET_AREA_040'),
    '4F REGINAKA - Visit': LetItDieLocationData(7200008, 'room_visit', '01-10', 'MET_FLR_04|MET_AREA_V440'),
    '5F JOTEN-JIMA - Visit': LetItDieLocationData(7200009, 'room_visit', '01-10', 'MET_FLR_05|MET_AREA_050'),
    '5F HYAKUDORI - Visit': LetItDieLocationData(7200010, 'room_visit', '01-10', 'MET_FLR_05|MET_AREA_051'),
    '5F SOMAGAWA - Visit': LetItDieLocationData(7200011, 'room_visit', '01-10', 'MET_FLR_05|MET_AREA_V103'),
    '5F OMENO-INARI - Visit': LetItDieLocationData(7200012, 'room_visit', '01-10', 'MET_FLR_05|MET_AREA_V450'),
    '6F MOKA-MAGOME - Visit': LetItDieLocationData(7200013, 'room_visit', '01-10', 'MET_FLR_06|MET_AREA_061'),
    '6F MEKAROKU-GO - Visit': LetItDieLocationData(7200014, 'room_visit', '01-10', 'MET_FLR_06|MET_AREA_062'),
    '7F DANEDA - Visit': LetItDieLocationData(7200015, 'room_visit', '01-10', 'MET_FLR_07|MET_AREA_070'),
    '7F YUKI - Visit': LetItDieLocationData(7200016, 'room_visit', '01-10', 'MET_FLR_07|MET_AREA_072'),
    '8F META-KOYA - Visit': LetItDieLocationData(7200017, 'room_visit', '01-10', 'MET_FLR_08|MET_AREA_080'),
    '8F NIKO-SENZOKU - Visit': LetItDieLocationData(7200018, 'room_visit', '01-10', 'MET_FLR_08|MET_AREA_081'),
    '8F KO-ONI - Visit': LetItDieLocationData(7200019, 'room_visit', '01-10', 'MET_FLR_08|MET_AREA_V480'),
    '9F NASHIYOGUCHI - Visit': LetItDieLocationData(7200020, 'room_visit', '01-10', 'MET_FLR_09|MET_AREA_091'),
    '9F YOSHIKI-DANI - Visit': LetItDieLocationData(7200021, 'room_visit', '01-10', 'MET_FLR_09|MET_AREA_092'),
    '9F YONEGUCHI - Visit': LetItDieLocationData(7200022, 'room_visit', '01-10', 'MET_FLR_09|MET_AREA_V093'),
    '10F OMENO-SOTO - Visit': LetItDieLocationData(7200023, 'room_visit', '01-10', 'MET_FLR_10|MET_AREA_101'),
    '10F SHIMO-OMENO - Visit': LetItDieLocationData(7200024, 'room_visit', '01-10', 'MET_FLR_10|MET_AREA_102'),
    '11F MAKA-TSUTSUMI - Visit': LetItDieLocationData(7200025, 'room_visit', '11-20', 'ARC_FLR_01|ARC_AREA_011'),
    '11F NOKEJIRI - Visit': LetItDieLocationData(7200026, 'room_visit', '11-20', 'ARC_FLR_01|ARC_AREA_012'),
    '12F SEYANE - Visit': LetItDieLocationData(7200027, 'room_visit', '11-20', 'ARC_FLR_02|ARC_AREA_020'),
    '12F UKONGAOKA - Visit': LetItDieLocationData(7200028, 'room_visit', '11-20', 'ARC_FLR_02|ARC_AREA_021'),
    '12F FUGA-DOKORO - Visit': LetItDieLocationData(7200029, 'room_visit', '11-20', 'ARC_FLR_02|ARC_AREA_V420'),
    '13F MOMOHARA - Visit': LetItDieLocationData(7200030, 'room_visit', '11-20', 'ARC_FLR_03|ARC_AREA_030'),
    '13F KAMOTO - Visit': LetItDieLocationData(7200031, 'room_visit', '11-20', 'ARC_FLR_03|ARC_AREA_031'),
    '14F YAMADAI - Visit': LetItDieLocationData(7200032, 'room_visit', '11-20', 'ARC_FLR_04|ARC_AREA_040'),
    '14F KOSHI-TAGAWA - Visit': LetItDieLocationData(7200033, 'room_visit', '11-20', 'ARC_FLR_04|ARC_AREA_V072'),
    '14F FUNE-HASHI - Visit': LetItDieLocationData(7200034, 'room_visit', '11-20', 'ARC_FLR_04|ARC_AREA_V440'),
    '15F USOGAYA - Visit': LetItDieLocationData(7200035, 'room_visit', '11-20', 'ARC_FLR_05|ARC_AREA_050'),
    '15F UGE - Visit': LetItDieLocationData(7200036, 'room_visit', '11-20', 'ARC_FLR_05|ARC_AREA_052'),
    '16F KAGA - Visit': LetItDieLocationData(7200037, 'room_visit', '11-20', 'ARC_FLR_06|ARC_AREA_061'),
    '17F KINUTAMIN - Visit': LetItDieLocationData(7200038, 'room_visit', '11-20', 'ARC_FLR_07|ARC_AREA_070'),
    '17F KYUZAKA - Visit': LetItDieLocationData(7200039, 'room_visit', '11-20', 'ARC_FLR_07|ARC_AREA_V470'),
    '18F TEMO-UMA - Visit': LetItDieLocationData(7200040, 'room_visit', '11-20', 'ARC_FLR_08|ARC_AREA_080'),
    '18F TATA - Visit': LetItDieLocationData(7200041, 'room_visit', '11-20', 'ARC_FLR_08|ARC_AREA_081'),
    '19F DAIDA - Visit': LetItDieLocationData(7200042, 'room_visit', '11-20', 'ARC_FLR_09|ARC_AREA_090'),
    '19F CHITOSE-MEI - Visit': LetItDieLocationData(7200043, 'room_visit', '11-20', 'ARC_FLR_09|ARC_AREA_091'),
    '19F HIBIKI - Visit': LetItDieLocationData(7200044, 'room_visit', '11-20', 'ARC_FLR_09|ARC_AREA_V092'),
    '20F NORA - Visit': LetItDieLocationData(7200045, 'room_visit', '11-20', 'ARC_FLR_10|ARC_AREA_100'),
    '20F HACHIYANMA - Visit': LetItDieLocationData(7200046, 'room_visit', '11-20', 'ARC_FLR_10|ARC_AREA_101'),
    '20F MONEGI - Visit': LetItDieLocationData(7200047, 'room_visit', '11-20', 'ARC_FLR_10|ARC_AREA_102'),
    '21F AKAMI - Visit': LetItDieLocationData(7200048, 'room_visit', '21-30', 'AMS_FLR_01|AMS_AREA_010'),
    '21F ARIGURE - Visit': LetItDieLocationData(7200049, 'room_visit', '21-30', 'AMS_FLR_01|AMS_AREA_011'),
    '22F KAWABE - Visit': LetItDieLocationData(7200050, 'room_visit', '21-30', 'AMS_FLR_02|AMS_AREA_020'),
    '22F IWAJIMA - Visit': LetItDieLocationData(7200051, 'room_visit', '21-30', 'AMS_FLR_02|AMS_AREA_V001'),
    '22F HIZASHI-GAOKA - Visit': LetItDieLocationData(7200052, 'room_visit', '21-30', 'AMS_FLR_02|AMS_AREA_V032'),
    '23F HONKAWA - Visit': LetItDieLocationData(7200053, 'room_visit', '21-30', 'AMS_FLR_03|AMS_AREA_030'),
    '23F ECHIZEN-JIMA - Visit': LetItDieLocationData(7200054, 'room_visit', '21-30', 'AMS_FLR_03|AMS_AREA_031'),
    '23F SENSU-BASHI - Visit': LetItDieLocationData(7200055, 'room_visit', '21-30', 'AMS_FLR_03|AMS_AREA_V003'),
    '24F MORIBA - Visit': LetItDieLocationData(7200056, 'room_visit', '21-30', 'AMS_FLR_04|AMS_AREA_040'),
    '24F SUMIKIYO - Visit': LetItDieLocationData(7200057, 'room_visit', '21-30', 'AMS_FLR_04|AMS_AREA_041'),
    '24F AGASU - Visit': LetItDieLocationData(7200058, 'room_visit', '21-30', 'AMS_FLR_04|AMS_AREA_042'),
    '25F KANIE - Visit': LetItDieLocationData(7200059, 'room_visit', '21-30', 'AMS_FLR_05|AMS_AREA_050'),
    '25F OSHI-HAMA - Visit': LetItDieLocationData(7200060, 'room_visit', '21-30', 'AMS_FLR_05|AMS_AREA_V004'),
    '26F OSHIMI - Visit': LetItDieLocationData(7200061, 'room_visit', '21-30', 'AMS_FLR_06|AMS_AREA_060'),
    '26F SHIMEMENO - Visit': LetItDieLocationData(7200062, 'room_visit', '21-30', 'AMS_FLR_06|AMS_AREA_061'),
    '26F HATAKE-GARA - Visit': LetItDieLocationData(7200063, 'room_visit', '21-30', 'AMS_FLR_06|AMS_AREA_V033'),
    '27F SHINKO-BASHI - Visit': LetItDieLocationData(7200064, 'room_visit', '21-30', 'AMS_FLR_07|AMS_AREA_070'),
    '27F KUROKAWA - Visit': LetItDieLocationData(7200065, 'room_visit', '21-30', 'AMS_FLR_07|AMS_AREA_V005'),
    '27F YUKIYOSHI - Visit': LetItDieLocationData(7200066, 'room_visit', '21-30', 'AMS_FLR_07|AMS_AREA_V006'),
    '28F HYAKKOKU - Visit': LetItDieLocationData(7200067, 'room_visit', '21-30', 'AMS_FLR_08|AMS_AREA_080'),
    '28F HYAKUDA - Visit': LetItDieLocationData(7200068, 'room_visit', '21-30', 'AMS_FLR_08|AMS_AREA_081'),
    '29F HASHIDAKA - Visit': LetItDieLocationData(7200069, 'room_visit', '21-30', 'AMS_FLR_09|AMS_AREA_090'),
    '30F SAIGETSU - Visit': LetItDieLocationData(7200070, 'room_visit', '21-30', 'AMS_FLR_10|AMS_AREA_100'),
    '30F TOWADA - Visit': LetItDieLocationData(7200071, 'room_visit', '21-30', 'AMS_FLR_10|AMS_AREA_101'),
    '30F NANBOKUCHO - Visit': LetItDieLocationData(7200072, 'room_visit', '21-30', 'AMS_FLR_10|AMS_AREA_V034'),
    '31F OBARA - Visit': LetItDieLocationData(7200073, 'room_visit', '31-40', 'RFT_FLR_01|RFT_AREA_011'),
    '31F KOI - Visit': LetItDieLocationData(7200074, 'room_visit', '31-40', 'RFT_FLR_01|RFT_AREA_012'),
    '32F OSUKI - Visit': LetItDieLocationData(7200075, 'room_visit', '31-40', 'RFT_FLR_02|RFT_AREA_021'),
    '32F KATSUMA - Visit': LetItDieLocationData(7200076, 'room_visit', '31-40', 'RFT_FLR_02|RFT_AREA_022'),
    '32F KOSHI-YAMA - Visit': LetItDieLocationData(7200077, 'room_visit', '31-40', 'RFT_FLR_02|RFT_AREA_023'),
    '32F SHIROKIN - Visit': LetItDieLocationData(7200078, 'room_visit', '31-40', 'RFT_FLR_02|RFT_AREA_V029'),
    '33F TOGOSE - Visit': LetItDieLocationData(7200079, 'room_visit', '31-40', 'RFT_FLR_03|RFT_AREA_031'),
    '33F UCHINOBU - Visit': LetItDieLocationData(7200080, 'room_visit', '31-40', 'RFT_FLR_03|RFT_AREA_032'),
    '33F AKABADAI - Visit': LetItDieLocationData(7200081, 'room_visit', '31-40', 'RFT_FLR_03|RFT_AREA_V001'),
    '34F NITANDA - Visit': LetItDieLocationData(7200082, 'room_visit', '31-40', 'RFT_FLR_04|RFT_AREA_041'),
    '34F OTANI-YAMA - Visit': LetItDieLocationData(7200083, 'room_visit', '31-40', 'RFT_FLR_04|RFT_AREA_V002'),
    '34F KOHASHI - Visit': LetItDieLocationData(7200084, 'room_visit', '31-40', 'RFT_FLR_04|RFT_AREA_V003'),
    '35F SHINA-YAMA - Visit': LetItDieLocationData(7200085, 'room_visit', '31-40', 'RFT_FLR_05|RFT_AREA_051'),
    '35F WAKABA - Visit': LetItDieLocationData(7200086, 'room_visit', '31-40', 'RFT_FLR_05|RFT_AREA_V000'),
    '35F DAINOBA - Visit': LetItDieLocationData(7200087, 'room_visit', '31-40', 'RFT_FLR_05|RFT_AREA_V030'),
    '36F ITANODAI - Visit': LetItDieLocationData(7200088, 'room_visit', '31-40', 'RFT_FLR_06|RFT_AREA_061'),
    '36F YATSUO - Visit': LetItDieLocationData(7200089, 'room_visit', '31-40', 'RFT_FLR_06|RFT_AREA_062'),
    '36F HIRANUMA - Visit': LetItDieLocationData(7200090, 'room_visit', '31-40', 'RFT_FLR_06|RFT_AREA_063'),
    '36F MOMONOKI-ZAKA - Visit': LetItDieLocationData(7200091, 'room_visit', '31-40', 'RFT_FLR_06|RFT_AREA_V004'),
    '37F HIROMATSU - Visit': LetItDieLocationData(7200092, 'room_visit', '31-40', 'RFT_FLR_07|RFT_AREA_071'),
    '37F MITSUBA - Visit': LetItDieLocationData(7200093, 'room_visit', '31-40', 'RFT_FLR_07|RFT_AREA_072'),
    '37F MOGURO - Visit': LetItDieLocationData(7200094, 'room_visit', '31-40', 'RFT_FLR_07|RFT_AREA_V005'),
    '38F YATAKA-CHO - Visit': LetItDieLocationData(7200095, 'room_visit', '31-40', 'RFT_FLR_08|RFT_AREA_081'),
    '38F EBATA - Visit': LetItDieLocationData(7200096, 'room_visit', '31-40', 'RFT_FLR_08|RFT_AREA_082'),
    '38F KOBA - Visit': LetItDieLocationData(7200097, 'room_visit', '31-40', 'RFT_FLR_08|RFT_AREA_V006'),
    '38F TAKANOWA - Visit': LetItDieLocationData(7200098, 'room_visit', '31-40', 'RFT_FLR_08|RFT_AREA_V031'),
    '39F NAKASAKI - Visit': LetItDieLocationData(7200099, 'room_visit', '31-40', 'RFT_FLR_09|RFT_AREA_091'),
    '39F HARATSUKA - Visit': LetItDieLocationData(7200100, 'room_visit', '31-40', 'RFT_FLR_09|RFT_AREA_092'),
    '40F FUTAGI - Visit': LetItDieLocationData(7200101, 'room_visit', '31-40', 'RFT_FLR_10|RFT_AREA_101'),
}

HATER_LOCATIONS = {
    '1F IKEGARA - Hater': LetItDieLocationData(7201001, 'hater', '01-10', 'MET_FLR_01|MET_AREA_010'),
    '2F IMOKAWA-CHO - Hater': LetItDieLocationData(7201002, 'hater', '01-10', 'MET_FLR_02|MET_AREA_020'),
    '2F WANOKI - Hater': LetItDieLocationData(7201003, 'hater', '01-10', 'MET_FLR_02|MET_AREA_022'),
    '3F TAMATA - Hater': LetItDieLocationData(7201004, 'hater', '01-10', 'MET_FLR_03|MET_AREA_031'),
    '3F KAMI-IKEDOI - Hater': LetItDieLocationData(7201005, 'hater', '01-10', 'MET_FLR_03|MET_AREA_032'),
    '3F OMOKI - Hater': LetItDieLocationData(7201006, 'hater', '01-10', 'MET_FLR_03|MET_AREA_V030'),
    '4F TAGAHARA - Hater': LetItDieLocationData(7201007, 'hater', '01-10', 'MET_FLR_04|MET_AREA_040'),
    '4F REGINAKA - Hater': LetItDieLocationData(7201008, 'hater', '01-10', 'MET_FLR_04|MET_AREA_V440'),
    '5F JOTEN-JIMA - Hater': LetItDieLocationData(7201009, 'hater', '01-10', 'MET_FLR_05|MET_AREA_050'),
    '5F HYAKUDORI - Hater': LetItDieLocationData(7201010, 'hater', '01-10', 'MET_FLR_05|MET_AREA_051'),
    '5F SOMAGAWA - Hater': LetItDieLocationData(7201011, 'hater', '01-10', 'MET_FLR_05|MET_AREA_V103'),
    '5F OMENO-INARI - Hater': LetItDieLocationData(7201012, 'hater', '01-10', 'MET_FLR_05|MET_AREA_V450'),
    '6F MOKA-MAGOME - Hater': LetItDieLocationData(7201013, 'hater', '01-10', 'MET_FLR_06|MET_AREA_061'),
    '6F MEKAROKU-GO - Hater': LetItDieLocationData(7201014, 'hater', '01-10', 'MET_FLR_06|MET_AREA_062'),
    '7F DANEDA - Hater': LetItDieLocationData(7201015, 'hater', '01-10', 'MET_FLR_07|MET_AREA_070'),
    '7F YUKI - Hater': LetItDieLocationData(7201016, 'hater', '01-10', 'MET_FLR_07|MET_AREA_072'),
    '8F META-KOYA - Hater': LetItDieLocationData(7201017, 'hater', '01-10', 'MET_FLR_08|MET_AREA_080'),
    '8F NIKO-SENZOKU - Hater': LetItDieLocationData(7201018, 'hater', '01-10', 'MET_FLR_08|MET_AREA_081'),
    '8F KO-ONI - Hater': LetItDieLocationData(7201019, 'hater', '01-10', 'MET_FLR_08|MET_AREA_V480'),
    '9F NASHIYOGUCHI - Hater': LetItDieLocationData(7201020, 'hater', '01-10', 'MET_FLR_09|MET_AREA_091'),
    '9F YOSHIKI-DANI - Hater': LetItDieLocationData(7201021, 'hater', '01-10', 'MET_FLR_09|MET_AREA_092'),
    '9F YONEGUCHI - Hater': LetItDieLocationData(7201022, 'hater', '01-10', 'MET_FLR_09|MET_AREA_V093'),
    '10F OMENO-SOTO - Hater': LetItDieLocationData(7201023, 'hater', '01-10', 'MET_FLR_10|MET_AREA_101'),
    '10F SHIMO-OMENO - Hater': LetItDieLocationData(7201024, 'hater', '01-10', 'MET_FLR_10|MET_AREA_102'),
    '11F MAKA-TSUTSUMI - Hater': LetItDieLocationData(7201025, 'hater', '11-20', 'ARC_FLR_01|ARC_AREA_011'),
    '11F NOKEJIRI - Hater': LetItDieLocationData(7201026, 'hater', '11-20', 'ARC_FLR_01|ARC_AREA_012'),
    '12F SEYANE - Hater': LetItDieLocationData(7201027, 'hater', '11-20', 'ARC_FLR_02|ARC_AREA_020'),
    '12F UKONGAOKA - Hater': LetItDieLocationData(7201028, 'hater', '11-20', 'ARC_FLR_02|ARC_AREA_021'),
    '12F FUGA-DOKORO - Hater': LetItDieLocationData(7201029, 'hater', '11-20', 'ARC_FLR_02|ARC_AREA_V420'),
    '13F MOMOHARA - Hater': LetItDieLocationData(7201030, 'hater', '11-20', 'ARC_FLR_03|ARC_AREA_030'),
    '13F KAMOTO - Hater': LetItDieLocationData(7201031, 'hater', '11-20', 'ARC_FLR_03|ARC_AREA_031'),
    '14F YAMADAI - Hater': LetItDieLocationData(7201032, 'hater', '11-20', 'ARC_FLR_04|ARC_AREA_040'),
    '14F KOSHI-TAGAWA - Hater': LetItDieLocationData(7201033, 'hater', '11-20', 'ARC_FLR_04|ARC_AREA_V072'),
    '14F FUNE-HASHI - Hater': LetItDieLocationData(7201034, 'hater', '11-20', 'ARC_FLR_04|ARC_AREA_V440'),
    '15F USOGAYA - Hater': LetItDieLocationData(7201035, 'hater', '11-20', 'ARC_FLR_05|ARC_AREA_050'),
    '15F UGE - Hater': LetItDieLocationData(7201036, 'hater', '11-20', 'ARC_FLR_05|ARC_AREA_052'),
    '16F KAGA - Hater': LetItDieLocationData(7201037, 'hater', '11-20', 'ARC_FLR_06|ARC_AREA_061'),
    '17F KINUTAMIN - Hater': LetItDieLocationData(7201038, 'hater', '11-20', 'ARC_FLR_07|ARC_AREA_070'),
    '17F KYUZAKA - Hater': LetItDieLocationData(7201039, 'hater', '11-20', 'ARC_FLR_07|ARC_AREA_V470'),
    '18F TEMO-UMA - Hater': LetItDieLocationData(7201040, 'hater', '11-20', 'ARC_FLR_08|ARC_AREA_080'),
    '18F TATA - Hater': LetItDieLocationData(7201041, 'hater', '11-20', 'ARC_FLR_08|ARC_AREA_081'),
    '19F DAIDA - Hater': LetItDieLocationData(7201042, 'hater', '11-20', 'ARC_FLR_09|ARC_AREA_090'),
    '19F CHITOSE-MEI - Hater': LetItDieLocationData(7201043, 'hater', '11-20', 'ARC_FLR_09|ARC_AREA_091'),
    '19F HIBIKI - Hater': LetItDieLocationData(7201044, 'hater', '11-20', 'ARC_FLR_09|ARC_AREA_V092'),
    '20F NORA - Hater': LetItDieLocationData(7201045, 'hater', '11-20', 'ARC_FLR_10|ARC_AREA_100'),
    '20F HACHIYANMA - Hater': LetItDieLocationData(7201046, 'hater', '11-20', 'ARC_FLR_10|ARC_AREA_101'),
    '20F MONEGI - Hater': LetItDieLocationData(7201047, 'hater', '11-20', 'ARC_FLR_10|ARC_AREA_102'),
    '21F AKAMI - Hater': LetItDieLocationData(7201048, 'hater', '21-30', 'AMS_FLR_01|AMS_AREA_010'),
    '21F ARIGURE - Hater': LetItDieLocationData(7201049, 'hater', '21-30', 'AMS_FLR_01|AMS_AREA_011'),
    '22F KAWABE - Hater': LetItDieLocationData(7201050, 'hater', '21-30', 'AMS_FLR_02|AMS_AREA_020'),
    '22F IWAJIMA - Hater': LetItDieLocationData(7201051, 'hater', '21-30', 'AMS_FLR_02|AMS_AREA_V001'),
    '22F HIZASHI-GAOKA - Hater': LetItDieLocationData(7201052, 'hater', '21-30', 'AMS_FLR_02|AMS_AREA_V032'),
    '23F HONKAWA - Hater': LetItDieLocationData(7201053, 'hater', '21-30', 'AMS_FLR_03|AMS_AREA_030'),
    '23F ECHIZEN-JIMA - Hater': LetItDieLocationData(7201054, 'hater', '21-30', 'AMS_FLR_03|AMS_AREA_031'),
    '23F SENSU-BASHI - Hater': LetItDieLocationData(7201055, 'hater', '21-30', 'AMS_FLR_03|AMS_AREA_V003'),
    '24F MORIBA - Hater': LetItDieLocationData(7201056, 'hater', '21-30', 'AMS_FLR_04|AMS_AREA_040'),
    '24F SUMIKIYO - Hater': LetItDieLocationData(7201057, 'hater', '21-30', 'AMS_FLR_04|AMS_AREA_041'),
    '24F AGASU - Hater': LetItDieLocationData(7201058, 'hater', '21-30', 'AMS_FLR_04|AMS_AREA_042'),
    '25F KANIE - Hater': LetItDieLocationData(7201059, 'hater', '21-30', 'AMS_FLR_05|AMS_AREA_050'),
    '25F OSHI-HAMA - Hater': LetItDieLocationData(7201060, 'hater', '21-30', 'AMS_FLR_05|AMS_AREA_V004'),
    '26F OSHIMI - Hater': LetItDieLocationData(7201061, 'hater', '21-30', 'AMS_FLR_06|AMS_AREA_060'),
    '26F SHIMEMENO - Hater': LetItDieLocationData(7201062, 'hater', '21-30', 'AMS_FLR_06|AMS_AREA_061'),
    '26F HATAKE-GARA - Hater': LetItDieLocationData(7201063, 'hater', '21-30', 'AMS_FLR_06|AMS_AREA_V033'),
    '27F SHINKO-BASHI - Hater': LetItDieLocationData(7201064, 'hater', '21-30', 'AMS_FLR_07|AMS_AREA_070'),
    '27F KUROKAWA - Hater': LetItDieLocationData(7201065, 'hater', '21-30', 'AMS_FLR_07|AMS_AREA_V005'),
    '27F YUKIYOSHI - Hater': LetItDieLocationData(7201066, 'hater', '21-30', 'AMS_FLR_07|AMS_AREA_V006'),
    '28F HYAKKOKU - Hater': LetItDieLocationData(7201067, 'hater', '21-30', 'AMS_FLR_08|AMS_AREA_080'),
    '28F HYAKUDA - Hater': LetItDieLocationData(7201068, 'hater', '21-30', 'AMS_FLR_08|AMS_AREA_081'),
    '29F HASHIDAKA - Hater': LetItDieLocationData(7201069, 'hater', '21-30', 'AMS_FLR_09|AMS_AREA_090'),
    '30F SAIGETSU - Hater': LetItDieLocationData(7201070, 'hater', '21-30', 'AMS_FLR_10|AMS_AREA_100'),
    '30F TOWADA - Hater': LetItDieLocationData(7201071, 'hater', '21-30', 'AMS_FLR_10|AMS_AREA_101'),
    '30F NANBOKUCHO - Hater': LetItDieLocationData(7201072, 'hater', '21-30', 'AMS_FLR_10|AMS_AREA_V034'),
    '31F OBARA - Hater': LetItDieLocationData(7201073, 'hater', '31-40', 'RFT_FLR_01|RFT_AREA_011'),
    '31F KOI - Hater': LetItDieLocationData(7201074, 'hater', '31-40', 'RFT_FLR_01|RFT_AREA_012'),
    '32F OSUKI - Hater': LetItDieLocationData(7201075, 'hater', '31-40', 'RFT_FLR_02|RFT_AREA_021'),
    '32F KATSUMA - Hater': LetItDieLocationData(7201076, 'hater', '31-40', 'RFT_FLR_02|RFT_AREA_022'),
    '32F KOSHI-YAMA - Hater': LetItDieLocationData(7201077, 'hater', '31-40', 'RFT_FLR_02|RFT_AREA_023'),
    '32F SHIROKIN - Hater': LetItDieLocationData(7201078, 'hater', '31-40', 'RFT_FLR_02|RFT_AREA_V029'),
    '33F TOGOSE - Hater': LetItDieLocationData(7201079, 'hater', '31-40', 'RFT_FLR_03|RFT_AREA_031'),
    '33F UCHINOBU - Hater': LetItDieLocationData(7201080, 'hater', '31-40', 'RFT_FLR_03|RFT_AREA_032'),
    '33F AKABADAI - Hater': LetItDieLocationData(7201081, 'hater', '31-40', 'RFT_FLR_03|RFT_AREA_V001'),
    '34F NITANDA - Hater': LetItDieLocationData(7201082, 'hater', '31-40', 'RFT_FLR_04|RFT_AREA_041'),
    '34F OTANI-YAMA - Hater': LetItDieLocationData(7201083, 'hater', '31-40', 'RFT_FLR_04|RFT_AREA_V002'),
    '34F KOHASHI - Hater': LetItDieLocationData(7201084, 'hater', '31-40', 'RFT_FLR_04|RFT_AREA_V003'),
    '35F SHINA-YAMA - Hater': LetItDieLocationData(7201085, 'hater', '31-40', 'RFT_FLR_05|RFT_AREA_051'),
    '35F WAKABA - Hater': LetItDieLocationData(7201086, 'hater', '31-40', 'RFT_FLR_05|RFT_AREA_V000'),
    '35F DAINOBA - Hater': LetItDieLocationData(7201087, 'hater', '31-40', 'RFT_FLR_05|RFT_AREA_V030'),
    '36F ITANODAI - Hater': LetItDieLocationData(7201088, 'hater', '31-40', 'RFT_FLR_06|RFT_AREA_061'),
    '36F YATSUO - Hater': LetItDieLocationData(7201089, 'hater', '31-40', 'RFT_FLR_06|RFT_AREA_062'),
    '36F HIRANUMA - Hater': LetItDieLocationData(7201090, 'hater', '31-40', 'RFT_FLR_06|RFT_AREA_063'),
    '36F MOMONOKI-ZAKA - Hater': LetItDieLocationData(7201091, 'hater', '31-40', 'RFT_FLR_06|RFT_AREA_V004'),
    '37F HIROMATSU - Hater': LetItDieLocationData(7201092, 'hater', '31-40', 'RFT_FLR_07|RFT_AREA_071'),
    '37F MITSUBA - Hater': LetItDieLocationData(7201093, 'hater', '31-40', 'RFT_FLR_07|RFT_AREA_072'),
    '37F MOGURO - Hater': LetItDieLocationData(7201094, 'hater', '31-40', 'RFT_FLR_07|RFT_AREA_V005'),
    '38F YATAKA-CHO - Hater': LetItDieLocationData(7201095, 'hater', '31-40', 'RFT_FLR_08|RFT_AREA_081'),
    '38F EBATA - Hater': LetItDieLocationData(7201096, 'hater', '31-40', 'RFT_FLR_08|RFT_AREA_082'),
    '38F KOBA - Hater': LetItDieLocationData(7201097, 'hater', '31-40', 'RFT_FLR_08|RFT_AREA_V006'),
    '38F TAKANOWA - Hater': LetItDieLocationData(7201098, 'hater', '31-40', 'RFT_FLR_08|RFT_AREA_V031'),
    '39F NAKASAKI - Hater': LetItDieLocationData(7201099, 'hater', '31-40', 'RFT_FLR_09|RFT_AREA_091'),
    '39F HARATSUKA - Hater': LetItDieLocationData(7201100, 'hater', '31-40', 'RFT_FLR_09|RFT_AREA_092'),
    '40F FUTAGI - Hater': LetItDieLocationData(7201101, 'hater', '31-40', 'RFT_FLR_10|RFT_AREA_101'),
}

MINIBOSS_LOCATIONS = {
    '3F TAMATA - COEN': LetItDieLocationData(7202001, 'miniboss', '01-10', 'MET_FLR_03|MET_AREA_031|COEN'),
    '6F MOKA-MAGOME - JIN-DIE': LetItDieLocationData(7202002, 'miniboss', '01-10', 'MET_FLR_06|MET_AREA_061|JIN-DIE'),
    '11F MAKA-TSUTSUMI - GOTO-9': LetItDieLocationData(7202003, 'miniboss', '11-20', 'ARC_FLR_01|ARC_AREA_011|GOTO-9'),
    '16F KAGA - JIN-DIE': LetItDieLocationData(7202004, 'miniboss', '11-20', 'ARC_FLR_06|ARC_AREA_061|JIN-DIE'),
    '23F ECHIZEN-JIMA - GOTO-9': LetItDieLocationData(7202005, 'miniboss', '21-30', 'AMS_FLR_03|AMS_AREA_031|GOTO-9'),
    '26F OSHIMI - COEN': LetItDieLocationData(7202006, 'miniboss', '21-30', 'AMS_FLR_06|AMS_AREA_060|COEN'),
    '26F SHIMEMENO - JIN-DIE': LetItDieLocationData(7202007, 'miniboss', '21-30', 'AMS_FLR_06|AMS_AREA_061|JIN-DIE'),
    '32F KATSUMA - U-10': LetItDieLocationData(7202008, 'miniboss', '31-40', 'RFT_FLR_02|RFT_AREA_022|U-10'),
    '34F NITANDA - COEN': LetItDieLocationData(7202009, 'miniboss', '31-40', 'RFT_FLR_04|RFT_AREA_041|COEN'),
    '36F ITANODAI - GOTO-9': LetItDieLocationData(7202010, 'miniboss', '31-40', 'RFT_FLR_06|RFT_AREA_061|GOTO-9'),
    '38F EBATA - JIN-DIE': LetItDieLocationData(7202011, 'miniboss', '31-40', 'RFT_FLR_08|RFT_AREA_082|JIN-DIE'),
}

MUSHROOM_CLUB_LOCATIONS = {
    'Mushroom Club - Squeezer': LetItDieLocationData(7203001, 'mushroom_club', 'Waiting Room', 'SKL_ABPUP_01|MSR_051|1'),
    'Mushroom Club - Super Squeezer': LetItDieLocationData(7203002, 'mushroom_club', 'Waiting Room', 'SKL_ABPUP_02|MSR_052|3'),
    'Mushroom Club - Sports Enthusiast': LetItDieLocationData(7203003, 'mushroom_club', 'Waiting Room', 'SKL_ARRNG_STATUP_SPO_P|MSR_052|1'),
    'Mushroom Club - Electrifier': LetItDieLocationData(7203004, 'mushroom_club', 'Waiting Room', 'SKL_ATKDEFUP_ELEC_01|MSR_051|2'),
    'Mushroom Club - Firestarter': LetItDieLocationData(7203005, 'mushroom_club', 'Waiting Room', 'SKL_ATKDEFUP_FIRE_01|MSR_051|2'),
    'Mushroom Club - Raging Bull': LetItDieLocationData(7203006, 'mushroom_club', 'Waiting Room', 'SKL_ATKDEFUP_HPLOW_02|MSR_052|2'),
    'Mushroom Club - Legendary Hero': LetItDieLocationData(7203007, 'mushroom_club', 'Waiting Room', 'SKL_ATKDEFUP_HPMAX_02|MSR_053|3'),
    'Mushroom Club - Hornet': LetItDieLocationData(7203008, 'mushroom_club', 'Waiting Room', 'SKL_ATKDEFUP_POISN_01|MSR_051|2'),
    'Mushroom Club - Samurai': LetItDieLocationData(7203009, 'mushroom_club', 'Waiting Room', 'SKL_ATKDEFUP_SLASH_01|MSR_051|2'),
    'Mushroom Club - Slugger': LetItDieLocationData(7203010, 'mushroom_club', 'Waiting Room', 'SKL_ATKDEFUP_STRK_01|MSR_051|2'),
    'Mushroom Club - Barbell': LetItDieLocationData(7203011, 'mushroom_club', 'Waiting Room', 'SKL_ATKUP_02|MSR_053|3'),
    'Mushroom Club - Serial Killer': LetItDieLocationData(7203012, 'mushroom_club', 'Waiting Room', 'SKL_ATKUP_NODMG|MSR_053|4'),
    'Mushroom Club - Payback': LetItDieLocationData(7203013, 'mushroom_club', 'Waiting Room', 'SKL_ATK_CHARGED|MSR_053|4'),
    'Mushroom Club - Five-leaf Clover': LetItDieLocationData(7203014, 'mushroom_club', 'Waiting Room', 'SKL_CRIUP_02|MSR_053|2'),
    'Mushroom Club - Living on the Edge': LetItDieLocationData(7203015, 'mushroom_club', 'Waiting Room', 'SKL_DEATH_PROOF_P|MSR_052|2'),
    'Mushroom Club - Long Tail': LetItDieLocationData(7203016, 'mushroom_club', 'Waiting Room', 'SKL_DECDUR_DOWN_01|MSR_051|1'),
    'Mushroom Club - Super Long Tail': LetItDieLocationData(7203017, 'mushroom_club', 'Waiting Room', 'SKL_DECDUR_DOWN_02|MSR_052|3'),
    'Mushroom Club - Diamond': LetItDieLocationData(7203018, 'mushroom_club', 'Waiting Room', 'SKL_DEFUP_02|MSR_053|3'),
    'Mushroom Club - Master Builder': LetItDieLocationData(7203019, 'mushroom_club', 'Waiting Room', 'SKL_DIY_UP_01|MSR_051|4'),
    'Mushroom Club - Professional Gymnast': LetItDieLocationData(7203020, 'mushroom_club', 'Waiting Room', 'SKL_DODGEUP_02|MSR_052|2'),
    'Mushroom Club - Vampire': LetItDieLocationData(7203021, 'mushroom_club', 'Waiting Room', 'SKL_DRAIN_01|MSR_052|4'),
    'Mushroom Club - Maintenance Staff': LetItDieLocationData(7203022, 'mushroom_club', 'Waiting Room', 'SKL_EV_DISCOUNT|MSR_053|2'),
    'Mushroom Club - Turbo-charged Engine': LetItDieLocationData(7203023, 'mushroom_club', 'Waiting Room', 'SKL_EXPUP_01|MSR_051|1'),
    'Mushroom Club - Nitro Boost': LetItDieLocationData(7203024, 'mushroom_club', 'Waiting Room', 'SKL_EXPUP_02|MSR_052|3'),
    'Mushroom Club - Wizard': LetItDieLocationData(7203025, 'mushroom_club', 'Waiting Room', 'SKL_FAN_UP_01|MSR_052|2'),
    'Mushroom Club - Indomitable Spirit ': LetItDieLocationData(7203026, 'mushroom_club', 'Waiting Room', 'SKL_HARD_STAN|MSR_051|3'),
    'Mushroom Club - One Shot One Kill': LetItDieLocationData(7203027, 'mushroom_club', 'Waiting Room', 'SKL_HEADSHOTUP|MSR_053|2'),
    'Mushroom Club - Multivitamin': LetItDieLocationData(7203028, 'mushroom_club', 'Waiting Room', 'SKL_HPCUREUP_01|MSR_051|1'),
    'Mushroom Club - Vitamin XXX': LetItDieLocationData(7203029, 'mushroom_club', 'Waiting Room', 'SKL_HPCUREUP_02|MSR_052|3'),
    'Mushroom Club - Heavy Tank': LetItDieLocationData(7203030, 'mushroom_club', 'Waiting Room', 'SKL_HPUP_02|MSR_053|3'),
    'Mushroom Club - Super Shock Absorber': LetItDieLocationData(7203031, 'mushroom_club', 'Waiting Room', 'SKL_LESDMG_FALLING_02|MSR_052|1'),
    'Mushroom Club - Master Ninja': LetItDieLocationData(7203032, 'mushroom_club', 'Waiting Room', 'SKL_LESDMG_STEALTH_02|MSR_052|1'),
    'Mushroom Club - Drill Sergeant': LetItDieLocationData(7203033, 'mushroom_club', 'Waiting Room', 'SKL_MIL_UP_01|MSR_051|4'),
    'Mushroom Club - Lucky Cat': LetItDieLocationData(7203034, 'mushroom_club', 'Waiting Room', 'SKL_MONEYUP_01|MSR_051|1'),
    'Mushroom Club - Golden Lucky Cat': LetItDieLocationData(7203035, 'mushroom_club', 'Waiting Room', 'SKL_MONEYUP_02|MSR_052|3'),
    'Mushroom Club - King of the Wolves': LetItDieLocationData(7203036, 'mushroom_club', 'Waiting Room', 'SKL_RGSPDUP_02|MSR_053|3'),
    'Mushroom Club - Treasure Hunter': LetItDieLocationData(7203037, 'mushroom_club', 'Waiting Room', 'SKL_SEARCHUP_ITEM|MSR_053|2'),
    'Mushroom Club - Poison Eater': LetItDieLocationData(7203038, 'mushroom_club', 'Waiting Room', 'SKL_SNOWWHITE|MSR_051|4'),
    'Mushroom Club - Marathon Runner': LetItDieLocationData(7203039, 'mushroom_club', 'Waiting Room', 'SKL_SPDUP_02|MSR_052|2'),
    'Mushroom Club - Medalist': LetItDieLocationData(7203040, 'mushroom_club', 'Waiting Room', 'SKL_SPO_UP_01|MSR_052|2'),
    'Mushroom Club - Mantis': LetItDieLocationData(7203041, 'mushroom_club', 'Waiting Room', 'SKL_SPRTUP_01|MSR_051|1'),
    'Mushroom Club - King Mantis': LetItDieLocationData(7203042, 'mushroom_club', 'Waiting Room', 'SKL_SPRTUP_02|MSR_052|3'),
    'Mushroom Club - Hide and Seek': LetItDieLocationData(7203043, 'mushroom_club', 'Waiting Room', 'SKL_STEALTHUP|MSR_051|3'),
    'Mushroom Club - Gold Heart': LetItDieLocationData(7203044, 'mushroom_club', 'Waiting Room', 'SKL_STMNUP_02|MSR_053|3'),
    'Mushroom Club - Superalloy': LetItDieLocationData(7203045, 'mushroom_club', 'Waiting Room', 'SKL_SUPER_ALLOY|MSR_052|2'),
    "Mushroom Club - Judge's Gavel": LetItDieLocationData(7203046, 'mushroom_club', 'Waiting Room', 'SKL_WDMG_DOWN|MSR_053|1'),
    'Mushroom Club - Barbarian': LetItDieLocationData(7203047, 'mushroom_club', 'Waiting Room', 'SKL_WEP_SPDUP|MSR_052|3'),
    'Mushroom Club - Dual Wielding Master': LetItDieLocationData(7203048, 'mushroom_club', 'Waiting Room', 'SKL_WWEP_ATKUP_01|MSR_052|2'),
}

GYAKUFUNSHA_LOCATIONS = {
    'OMOKI Gyaku-Funsha - Veneer Plank': LetItDieLocationData(7204001, 'gyakufunsha', '01-10', 'SHOP1|PRD_000|ITMT_WOOD_1'),
    'OMOKI Gyaku-Funsha - MDF': LetItDieLocationData(7204002, 'gyakufunsha', '01-10', 'SHOP1|PRD_001|ITMT_WOOD_2'),
    'OMOKI Gyaku-Funsha - Iron Scraps': LetItDieLocationData(7204003, 'gyakufunsha', '01-10', 'SHOP1|PRD_005|ITMT_IRON_1'),
    'OMOKI Gyaku-Funsha - Wire Mountain': LetItDieLocationData(7204004, 'gyakufunsha', '01-10', 'SHOP1|PRD_006|ITMT_IRON_2'),
    'OMOKI Gyaku-Funsha - Aluminum Scraps': LetItDieLocationData(7204005, 'gyakufunsha', '01-10', 'SHOP1|PRD_010|ITMT_ALUMI_1'),
    'OMOKI Gyaku-Funsha - Aluminum Can': LetItDieLocationData(7204006, 'gyakufunsha', '01-10', 'SHOP1|PRD_011|ITMT_ALUMI_2'),
    'OMOKI Gyaku-Funsha - Waste Oil': LetItDieLocationData(7204007, 'gyakufunsha', '01-10', 'SHOP1|PRD_015|ITMT_OIL_1'),
    'OMOKI Gyaku-Funsha - Vegetable Oil': LetItDieLocationData(7204008, 'gyakufunsha', '01-10', 'SHOP1|PRD_016|ITMT_OIL_2'),
    'OMOKI Gyaku-Funsha - Clump of Copper Scraps': LetItDieLocationData(7204009, 'gyakufunsha', '01-10', 'SHOP1|PRD_020|ITMT_COPPER_1'),
    'OMOKI Gyaku-Funsha - Piece of Broken Copperware': LetItDieLocationData(7204010, 'gyakufunsha', '01-10', 'SHOP1|PRD_021|ITMT_COPPER_2'),
    'OMOKI Gyaku-Funsha - Cotton': LetItDieLocationData(7204011, 'gyakufunsha', '01-10', 'SHOP1|PRD_025|ITMT_FIBER_1'),
    'OMOKI Gyaku-Funsha - Hemp': LetItDieLocationData(7204012, 'gyakufunsha', '01-10', 'SHOP1|PRD_026|ITMT_FIBER_2'),
    'OMOKI Gyaku-Funsha - Leather': LetItDieLocationData(7204013, 'gyakufunsha', '01-10', 'SHOP1|PRD_027|ITMT_FIBER_3'),
    'OMOKI Gyaku-Funsha - Wool': LetItDieLocationData(7204014, 'gyakufunsha', '01-10', 'SHOP1|PRD_028|ITMT_FIBER_4'),
    'OMOKI Gyaku-Funsha - Silk': LetItDieLocationData(7204015, 'gyakufunsha', '01-10', 'SHOP1|PRD_029|ITMT_FIBER_5'),
    'OMOKI Gyaku-Funsha - D.O.D. ARMS Blue Metal': LetItDieLocationData(7204016, 'gyakufunsha', '01-10', 'SHOP1|PRD_030|ITMT_STONE_DIY_1'),
    'OMOKI Gyaku-Funsha - D.O.D. ARMS Green Metal': LetItDieLocationData(7204017, 'gyakufunsha', '01-10', 'SHOP1|PRD_031|ITMT_STONE_DIY_2'),
    'OMOKI Gyaku-Funsha - War Ensemble Blue Metal': LetItDieLocationData(7204018, 'gyakufunsha', '01-10', 'SHOP1|PRD_034|ITMT_STONE_MIL_1'),
    'OMOKI Gyaku-Funsha - War Ensemble Green Metal': LetItDieLocationData(7204019, 'gyakufunsha', '01-10', 'SHOP1|PRD_035|ITMT_STONE_MIL_2'),
    'OMOKI Gyaku-Funsha - Candle Wolf Blue Metal': LetItDieLocationData(7204020, 'gyakufunsha', '01-10', 'SHOP1|PRD_038|ITMT_STONE_FAN_1'),
    'OMOKI Gyaku-Funsha - Candle Wolf Green Metal': LetItDieLocationData(7204021, 'gyakufunsha', '01-10', 'SHOP1|PRD_039|ITMT_STONE_FAN_2'),
    'OMOKI Gyaku-Funsha - M.I.L.K. Blue Metal': LetItDieLocationData(7204022, 'gyakufunsha', '01-10', 'SHOP1|PRD_042|ITMT_STONE_SPO_1'),
    'OMOKI Gyaku-Funsha - M.I.L.K. Green Metal': LetItDieLocationData(7204023, 'gyakufunsha', '01-10', 'SHOP1|PRD_043|ITMT_STONE_SPO_2'),
    'OMOKI Gyaku-Funsha - Scratch Metal': LetItDieLocationData(7204024, 'gyakufunsha', '01-10', 'SHOP1|PRD_046|ITMT_STONE_TBR_1'),
    'OMOKI Gyaku-Funsha - Hovering Metal': LetItDieLocationData(7204025, 'gyakufunsha', '01-10', 'SHOP1|PRD_048|ITMT_STONE_TBR_3'),
    'OMOKI Gyaku-Funsha - Reversal Metal': LetItDieLocationData(7204026, 'gyakufunsha', '01-10', 'SHOP1|PRD_050|ITMT_STONE_TBR_5'),
    'OMOKI Gyaku-Funsha - Blueprint - Combat Pickaxe': LetItDieLocationData(7204027, 'gyakufunsha', '01-10', 'SHOP1|PRD_059|ITMP_ARM_WP012_001'),
    'OMOKI Gyaku-Funsha - Blueprint - Fireworks Launcher': LetItDieLocationData(7204028, 'gyakufunsha', '01-10', 'SHOP1|PRD_087|ITMP_ARM_WP044_001'),
    'OMOKI Gyaku-Funsha - Blueprint - DIY Attack Head': LetItDieLocationData(7204029, 'gyakufunsha', '01-10', 'SHOP1|PRD_097|ITMP_DIY_HEAD_001'),
    'OMOKI Gyaku-Funsha - Blueprint - Dark Ryback Mask': LetItDieLocationData(7204030, 'gyakufunsha', '01-10', 'SHOP1|PRD_100|ITMP_MIL_HEAD_003'),
    'OMOKI Gyaku-Funsha - Blueprint - Doctor Drill Mask': LetItDieLocationData(7204031, 'gyakufunsha', '01-10', 'SHOP1|PRD_101|ITMP_DIY_HEAD_003'),
    "OMOKI Gyaku-Funsha - Blueprint - Special Forces' Beret": LetItDieLocationData(7204032, 'gyakufunsha', '01-10', 'SHOP1|PRD_112|ITMP_MIL_HEAD_009'),
    'OMOKI Gyaku-Funsha - Blueprint - Trucker Hat': LetItDieLocationData(7204033, 'gyakufunsha', '01-10', 'SHOP1|PRD_113|ITMP_DIY_HEAD_009'),
    'OMOKI Gyaku-Funsha - Blueprint - DIY Attack Coat': LetItDieLocationData(7204034, 'gyakufunsha', '01-10', 'SHOP1|PRD_137|ITMP_DIY_TOPS_001'),
    'OMOKI Gyaku-Funsha - Blueprint - Dark Ryback Body': LetItDieLocationData(7204035, 'gyakufunsha', '01-10', 'SHOP1|PRD_140|ITMP_MIL_TOPS_003'),
    'OMOKI Gyaku-Funsha - Blueprint - Doctor Drill Body': LetItDieLocationData(7204036, 'gyakufunsha', '01-10', 'SHOP1|PRD_141|ITMP_DIY_TOPS_003'),
    "OMOKI Gyaku-Funsha - Blueprint - Special Forces' Vest": LetItDieLocationData(7204037, 'gyakufunsha', '01-10', 'SHOP1|PRD_152|ITMP_MIL_TOPS_009'),
    'OMOKI Gyaku-Funsha - Blueprint - Trucker Apron': LetItDieLocationData(7204038, 'gyakufunsha', '01-10', 'SHOP1|PRD_153|ITMP_DIY_TOPS_009'),
    'OMOKI Gyaku-Funsha - Blueprint - DIY Attack Pants': LetItDieLocationData(7204039, 'gyakufunsha', '01-10', 'SHOP1|PRD_177|ITMP_DIY_BTM_001'),
    'OMOKI Gyaku-Funsha - Blueprint - Dark Ryback Pants': LetItDieLocationData(7204040, 'gyakufunsha', '01-10', 'SHOP1|PRD_180|ITMP_MIL_BTM_003'),
    'OMOKI Gyaku-Funsha - Blueprint - Doctor Drill Pants': LetItDieLocationData(7204041, 'gyakufunsha', '01-10', 'SHOP1|PRD_181|ITMP_DIY_BTM_003'),
    "OMOKI Gyaku-Funsha - Blueprint - Special Forces' Pants": LetItDieLocationData(7204042, 'gyakufunsha', '01-10', 'SHOP1|PRD_192|ITMP_MIL_BTM_009'),
    'OMOKI Gyaku-Funsha - Blueprint - Trucker Pants': LetItDieLocationData(7204043, 'gyakufunsha', '01-10', 'SHOP1|PRD_193|ITMP_DIY_BTM_009'),
    'KOSHI-TAGAWA Gyaku-Funsha - MDF': LetItDieLocationData(7204044, 'gyakufunsha', '11-20', 'SHOP6|PRD_001|ITMT_WOOD_2'),
    'KOSHI-TAGAWA Gyaku-Funsha - Wire Mountain': LetItDieLocationData(7204045, 'gyakufunsha', '11-20', 'SHOP6|PRD_006|ITMT_IRON_2'),
    'KOSHI-TAGAWA Gyaku-Funsha - Aluminum Can': LetItDieLocationData(7204046, 'gyakufunsha', '11-20', 'SHOP6|PRD_011|ITMT_ALUMI_2'),
    'KOSHI-TAGAWA Gyaku-Funsha - Vegetable Oil': LetItDieLocationData(7204047, 'gyakufunsha', '11-20', 'SHOP6|PRD_016|ITMT_OIL_2'),
    'KOSHI-TAGAWA Gyaku-Funsha - Piece of Broken Copperware': LetItDieLocationData(7204048, 'gyakufunsha', '11-20', 'SHOP6|PRD_021|ITMT_COPPER_2'),
    'KOSHI-TAGAWA Gyaku-Funsha - Cotton': LetItDieLocationData(7204049, 'gyakufunsha', '11-20', 'SHOP6|PRD_025|ITMT_FIBER_1'),
    'KOSHI-TAGAWA Gyaku-Funsha - Hemp': LetItDieLocationData(7204050, 'gyakufunsha', '11-20', 'SHOP6|PRD_026|ITMT_FIBER_2'),
    'KOSHI-TAGAWA Gyaku-Funsha - Leather': LetItDieLocationData(7204051, 'gyakufunsha', '11-20', 'SHOP6|PRD_027|ITMT_FIBER_3'),
    'KOSHI-TAGAWA Gyaku-Funsha - Wool': LetItDieLocationData(7204052, 'gyakufunsha', '11-20', 'SHOP6|PRD_028|ITMT_FIBER_4'),
    'KOSHI-TAGAWA Gyaku-Funsha - Silk': LetItDieLocationData(7204053, 'gyakufunsha', '11-20', 'SHOP6|PRD_029|ITMT_FIBER_5'),
    'KOSHI-TAGAWA Gyaku-Funsha - D.O.D. ARMS Green Metal': LetItDieLocationData(7204054, 'gyakufunsha', '11-20', 'SHOP6|PRD_031|ITMT_STONE_DIY_2'),
    'KOSHI-TAGAWA Gyaku-Funsha - War Ensemble Green Metal': LetItDieLocationData(7204055, 'gyakufunsha', '11-20', 'SHOP6|PRD_035|ITMT_STONE_MIL_2'),
    'KOSHI-TAGAWA Gyaku-Funsha - Candle Wolf Green Metal': LetItDieLocationData(7204056, 'gyakufunsha', '11-20', 'SHOP6|PRD_039|ITMT_STONE_FAN_2'),
    'KOSHI-TAGAWA Gyaku-Funsha - M.I.L.K. Green Metal': LetItDieLocationData(7204057, 'gyakufunsha', '11-20', 'SHOP6|PRD_043|ITMT_STONE_SPO_2'),
    'KOSHI-TAGAWA Gyaku-Funsha - Scratch Metal': LetItDieLocationData(7204058, 'gyakufunsha', '11-20', 'SHOP6|PRD_046|ITMT_STONE_TBR_1'),
    'KOSHI-TAGAWA Gyaku-Funsha - Bullet Metal': LetItDieLocationData(7204059, 'gyakufunsha', '11-20', 'SHOP6|PRD_047|ITMT_STONE_TBR_2'),
    'KOSHI-TAGAWA Gyaku-Funsha - Hovering Metal': LetItDieLocationData(7204060, 'gyakufunsha', '11-20', 'SHOP6|PRD_048|ITMT_STONE_TBR_3'),
    'KOSHI-TAGAWA Gyaku-Funsha - Bone Metal': LetItDieLocationData(7204061, 'gyakufunsha', '11-20', 'SHOP6|PRD_049|ITMT_STONE_TBR_4'),
    'KOSHI-TAGAWA Gyaku-Funsha - Reversal Metal': LetItDieLocationData(7204062, 'gyakufunsha', '11-20', 'SHOP6|PRD_050|ITMT_STONE_TBR_5'),
    'KOSHI-TAGAWA Gyaku-Funsha - Blueprint - Butterfly Knife': LetItDieLocationData(7204063, 'gyakufunsha', '11-20', 'SHOP6|PRD_052|ITMP_ARM_WP002_001'),
    'KOSHI-TAGAWA Gyaku-Funsha - Blueprint - Steel Axe': LetItDieLocationData(7204064, 'gyakufunsha', '11-20', 'SHOP6|PRD_053|ITMP_ARM_WP003_001'),
    'KOSHI-TAGAWA Gyaku-Funsha - Blueprint - Pitbull Shotgun': LetItDieLocationData(7204065, 'gyakufunsha', '11-20', 'SHOP6|PRD_066|ITMP_ARM_WP021_001'),
    'KOSHI-TAGAWA Gyaku-Funsha - Blueprint - KAMAS-A1 Assault Rifle': LetItDieLocationData(7204066, 'gyakufunsha', '11-20', 'SHOP6|PRD_074|ITMP_ARM_WP031_001'),
    'KOSHI-TAGAWA Gyaku-Funsha - Blueprint - Assault Force Head': LetItDieLocationData(7204067, 'gyakufunsha', '11-20', 'SHOP6|PRD_096|ITMP_MIL_HEAD_001'),
    "KOSHI-TAGAWA Gyaku-Funsha - Blueprint - Knight's Helm": LetItDieLocationData(7204068, 'gyakufunsha', '11-20', 'SHOP6|PRD_098|ITMP_FAN_HEAD_001'),
    'KOSHI-TAGAWA Gyaku-Funsha - Blueprint - Phantom Soldier Head': LetItDieLocationData(7204069, 'gyakufunsha', '11-20', 'SHOP6|PRD_104|ITMP_MIL_HEAD_005'),
    'KOSHI-TAGAWA Gyaku-Funsha - Blueprint - Night Scout Head': LetItDieLocationData(7204070, 'gyakufunsha', '11-20', 'SHOP6|PRD_108|ITMP_MIL_HEAD_007'),
    'KOSHI-TAGAWA Gyaku-Funsha - Blueprint - Assault Force Body': LetItDieLocationData(7204071, 'gyakufunsha', '11-20', 'SHOP6|PRD_136|ITMP_MIL_TOPS_001'),
    "KOSHI-TAGAWA Gyaku-Funsha - Blueprint - Knight's Armor": LetItDieLocationData(7204072, 'gyakufunsha', '11-20', 'SHOP6|PRD_138|ITMP_FAN_TOPS_001'),
    'KOSHI-TAGAWA Gyaku-Funsha - Blueprint - Phantom Soldier Body': LetItDieLocationData(7204073, 'gyakufunsha', '11-20', 'SHOP6|PRD_144|ITMP_MIL_TOPS_005'),
    'KOSHI-TAGAWA Gyaku-Funsha - Blueprint - Night Scout Body': LetItDieLocationData(7204074, 'gyakufunsha', '11-20', 'SHOP6|PRD_148|ITMP_MIL_TOPS_007'),
    'KOSHI-TAGAWA Gyaku-Funsha - Blueprint - Assault Force Pants': LetItDieLocationData(7204075, 'gyakufunsha', '11-20', 'SHOP6|PRD_176|ITMP_MIL_BTM_001'),
    "KOSHI-TAGAWA Gyaku-Funsha - Blueprint - Knight's Leggings": LetItDieLocationData(7204076, 'gyakufunsha', '11-20', 'SHOP6|PRD_178|ITMP_FAN_BTM_001'),
    'KOSHI-TAGAWA Gyaku-Funsha - Blueprint - Phantom Soldier Pants': LetItDieLocationData(7204077, 'gyakufunsha', '11-20', 'SHOP6|PRD_184|ITMP_MIL_BTM_005'),
    'KOSHI-TAGAWA Gyaku-Funsha - Blueprint - Night Scout Pants': LetItDieLocationData(7204078, 'gyakufunsha', '11-20', 'SHOP6|PRD_188|ITMP_MIL_BTM_007'),
    'YUKIYOSHI Gyaku-Funsha - Rosewood': LetItDieLocationData(7204079, 'gyakufunsha', '21-30', 'SHOP9|PRD_002|ITMT_WOOD_3'),
    'YUKIYOSHI Gyaku-Funsha - Walnut': LetItDieLocationData(7204080, 'gyakufunsha', '21-30', 'SHOP9|PRD_003|ITMT_WOOD_4'),
    'YUKIYOSHI Gyaku-Funsha - Mahogany': LetItDieLocationData(7204081, 'gyakufunsha', '21-30', 'SHOP9|PRD_004|ITMT_WOOD_5'),
    'YUKIYOSHI Gyaku-Funsha - Mass of Iron Bolts': LetItDieLocationData(7204082, 'gyakufunsha', '21-30', 'SHOP9|PRD_007|ITMT_IRON_3'),
    'YUKIYOSHI Gyaku-Funsha - Steel': LetItDieLocationData(7204083, 'gyakufunsha', '21-30', 'SHOP9|PRD_008|ITMT_IRON_4'),
    'YUKIYOSHI Gyaku-Funsha - Ultra-pure Iron': LetItDieLocationData(7204084, 'gyakufunsha', '21-30', 'SHOP9|PRD_009|ITMT_IRON_5'),
    'YUKIYOSHI Gyaku-Funsha - Aluminum Engine Part': LetItDieLocationData(7204085, 'gyakufunsha', '21-30', 'SHOP9|PRD_012|ITMT_ALUMI_3'),
    'YUKIYOSHI Gyaku-Funsha - Pure Aluminum': LetItDieLocationData(7204086, 'gyakufunsha', '21-30', 'SHOP9|PRD_013|ITMT_ALUMI_4'),
    'YUKIYOSHI Gyaku-Funsha - Aluminum Alloy 7075': LetItDieLocationData(7204087, 'gyakufunsha', '21-30', 'SHOP9|PRD_014|ITMT_ALUMI_5'),
    'YUKIYOSHI Gyaku-Funsha - Crude Oil': LetItDieLocationData(7204088, 'gyakufunsha', '21-30', 'SHOP9|PRD_017|ITMT_OIL_3'),
    'YUKIYOSHI Gyaku-Funsha - Mineral Oil': LetItDieLocationData(7204089, 'gyakufunsha', '21-30', 'SHOP9|PRD_018|ITMT_OIL_4'),
    'YUKIYOSHI Gyaku-Funsha - Chemo-synthesized Oil': LetItDieLocationData(7204090, 'gyakufunsha', '21-30', 'SHOP9|PRD_019|ITMT_OIL_5'),
    'YUKIYOSHI Gyaku-Funsha - Copper Wire Mountain': LetItDieLocationData(7204091, 'gyakufunsha', '21-30', 'SHOP9|PRD_022|ITMT_COPPER_3'),
    'YUKIYOSHI Gyaku-Funsha - Pure Copper': LetItDieLocationData(7204092, 'gyakufunsha', '21-30', 'SHOP9|PRD_023|ITMT_COPPER_4'),
    'YUKIYOSHI Gyaku-Funsha - Oxygen-free Copper': LetItDieLocationData(7204093, 'gyakufunsha', '21-30', 'SHOP9|PRD_024|ITMT_COPPER_5'),
    'YUKIYOSHI Gyaku-Funsha - Cotton': LetItDieLocationData(7204094, 'gyakufunsha', '21-30', 'SHOP9|PRD_025|ITMT_FIBER_1'),
    'YUKIYOSHI Gyaku-Funsha - Hemp': LetItDieLocationData(7204095, 'gyakufunsha', '21-30', 'SHOP9|PRD_026|ITMT_FIBER_2'),
    'YUKIYOSHI Gyaku-Funsha - Leather': LetItDieLocationData(7204096, 'gyakufunsha', '21-30', 'SHOP9|PRD_027|ITMT_FIBER_3'),
    'YUKIYOSHI Gyaku-Funsha - Wool': LetItDieLocationData(7204097, 'gyakufunsha', '21-30', 'SHOP9|PRD_028|ITMT_FIBER_4'),
    'YUKIYOSHI Gyaku-Funsha - Silk': LetItDieLocationData(7204098, 'gyakufunsha', '21-30', 'SHOP9|PRD_029|ITMT_FIBER_5'),
    'YUKIYOSHI Gyaku-Funsha - D.O.D. ARMS Black Metal': LetItDieLocationData(7204099, 'gyakufunsha', '21-30', 'SHOP9|PRD_032|ITMT_STONE_DIY_3'),
    'YUKIYOSHI Gyaku-Funsha - D.O.D. ARMS Red Metal': LetItDieLocationData(7204100, 'gyakufunsha', '21-30', 'SHOP9|PRD_033|ITMT_STONE_DIY_4'),
    'YUKIYOSHI Gyaku-Funsha - War Ensemble Black Metal': LetItDieLocationData(7204101, 'gyakufunsha', '21-30', 'SHOP9|PRD_036|ITMT_STONE_MIL_3'),
    'YUKIYOSHI Gyaku-Funsha - War Ensemble Red Metal': LetItDieLocationData(7204102, 'gyakufunsha', '21-30', 'SHOP9|PRD_037|ITMT_STONE_MIL_4'),
    'YUKIYOSHI Gyaku-Funsha - Candle Wolf Black Metal': LetItDieLocationData(7204103, 'gyakufunsha', '21-30', 'SHOP9|PRD_040|ITMT_STONE_FAN_3'),
    'YUKIYOSHI Gyaku-Funsha - Candle Wolf Red Metal': LetItDieLocationData(7204104, 'gyakufunsha', '21-30', 'SHOP9|PRD_041|ITMT_STONE_FAN_4'),
    'YUKIYOSHI Gyaku-Funsha - M.I.L.K. Black Metal': LetItDieLocationData(7204105, 'gyakufunsha', '21-30', 'SHOP9|PRD_044|ITMT_STONE_SPO_3'),
    'YUKIYOSHI Gyaku-Funsha - M.I.L.K. Red Metal': LetItDieLocationData(7204106, 'gyakufunsha', '21-30', 'SHOP9|PRD_045|ITMT_STONE_SPO_4'),
    'YUKIYOSHI Gyaku-Funsha - Scratch Metal': LetItDieLocationData(7204107, 'gyakufunsha', '21-30', 'SHOP9|PRD_046|ITMT_STONE_TBR_1'),
    'YUKIYOSHI Gyaku-Funsha - Bullet Metal': LetItDieLocationData(7204108, 'gyakufunsha', '21-30', 'SHOP9|PRD_047|ITMT_STONE_TBR_2'),
    'YUKIYOSHI Gyaku-Funsha - Hovering Metal': LetItDieLocationData(7204109, 'gyakufunsha', '21-30', 'SHOP9|PRD_048|ITMT_STONE_TBR_3'),
    'YUKIYOSHI Gyaku-Funsha - Bone Metal': LetItDieLocationData(7204110, 'gyakufunsha', '21-30', 'SHOP9|PRD_049|ITMT_STONE_TBR_4'),
    'YUKIYOSHI Gyaku-Funsha - Reversal Metal': LetItDieLocationData(7204111, 'gyakufunsha', '21-30', 'SHOP9|PRD_050|ITMT_STONE_TBR_5'),
    'YUKIYOSHI Gyaku-Funsha - Blueprint - Flame Wand': LetItDieLocationData(7204112, 'gyakufunsha', '21-30', 'SHOP9|PRD_072|ITMP_ARM_WP029_001'),
    'YUKIYOSHI Gyaku-Funsha - Blueprint - Bowling Stomper': LetItDieLocationData(7204113, 'gyakufunsha', '21-30', 'SHOP9|PRD_078|ITMP_ARM_WP035_001'),
    'YUKIYOSHI Gyaku-Funsha - Blueprint - Motor Psycho': LetItDieLocationData(7204114, 'gyakufunsha', '21-30', 'SHOP9|PRD_084|ITMP_ARM_WP041_001'),
    'YUKIYOSHI Gyaku-Funsha - Blueprint - Clay Figurine Helmet': LetItDieLocationData(7204115, 'gyakufunsha', '21-30', 'SHOP9|PRD_110|ITMP_FAN_HEAD_007'),
    'YUKIYOSHI Gyaku-Funsha - Blueprint - Splatter 13 Head': LetItDieLocationData(7204116, 'gyakufunsha', '21-30', 'SHOP9|PRD_135|ITMP_SPO_HEAD_019'),
    'YUKIYOSHI Gyaku-Funsha - Blueprint - Clay Figurine Armor': LetItDieLocationData(7204117, 'gyakufunsha', '21-30', 'SHOP9|PRD_150|ITMP_FAN_TOPS_007'),
    'YUKIYOSHI Gyaku-Funsha - Blueprint - Splatter 13 Body': LetItDieLocationData(7204118, 'gyakufunsha', '21-30', 'SHOP9|PRD_175|ITMP_SPO_TOPS_019'),
    'YUKIYOSHI Gyaku-Funsha - Blueprint - Clay Figurine Leggings': LetItDieLocationData(7204119, 'gyakufunsha', '21-30', 'SHOP9|PRD_190|ITMP_FAN_BTM_007'),
    'YUKIYOSHI Gyaku-Funsha - Blueprint - Splatter 13 Boots': LetItDieLocationData(7204120, 'gyakufunsha', '21-30', 'SHOP9|PRD_215|ITMP_SPO_BTM_019'),
    'HARATSUKA Gyaku-Funsha - Walnut': LetItDieLocationData(7204121, 'gyakufunsha', '31-40', 'SHOP14|PRD_003|ITMT_WOOD_4'),
    'HARATSUKA Gyaku-Funsha - Mahogany': LetItDieLocationData(7204122, 'gyakufunsha', '31-40', 'SHOP14|PRD_004|ITMT_WOOD_5'),
    'HARATSUKA Gyaku-Funsha - Steel': LetItDieLocationData(7204123, 'gyakufunsha', '31-40', 'SHOP14|PRD_008|ITMT_IRON_4'),
    'HARATSUKA Gyaku-Funsha - Ultra-pure Iron': LetItDieLocationData(7204124, 'gyakufunsha', '31-40', 'SHOP14|PRD_009|ITMT_IRON_5'),
    'HARATSUKA Gyaku-Funsha - Pure Aluminum': LetItDieLocationData(7204125, 'gyakufunsha', '31-40', 'SHOP14|PRD_013|ITMT_ALUMI_4'),
    'HARATSUKA Gyaku-Funsha - Aluminum Alloy 7075': LetItDieLocationData(7204126, 'gyakufunsha', '31-40', 'SHOP14|PRD_014|ITMT_ALUMI_5'),
    'HARATSUKA Gyaku-Funsha - Mineral Oil': LetItDieLocationData(7204127, 'gyakufunsha', '31-40', 'SHOP14|PRD_018|ITMT_OIL_4'),
    'HARATSUKA Gyaku-Funsha - Chemo-synthesized Oil': LetItDieLocationData(7204128, 'gyakufunsha', '31-40', 'SHOP14|PRD_019|ITMT_OIL_5'),
    'HARATSUKA Gyaku-Funsha - Pure Copper': LetItDieLocationData(7204129, 'gyakufunsha', '31-40', 'SHOP14|PRD_023|ITMT_COPPER_4'),
    'HARATSUKA Gyaku-Funsha - Oxygen-free Copper': LetItDieLocationData(7204130, 'gyakufunsha', '31-40', 'SHOP14|PRD_024|ITMT_COPPER_5'),
    'HARATSUKA Gyaku-Funsha - Cotton': LetItDieLocationData(7204131, 'gyakufunsha', '31-40', 'SHOP14|PRD_025|ITMT_FIBER_1'),
    'HARATSUKA Gyaku-Funsha - Hemp': LetItDieLocationData(7204132, 'gyakufunsha', '31-40', 'SHOP14|PRD_026|ITMT_FIBER_2'),
    'HARATSUKA Gyaku-Funsha - Leather': LetItDieLocationData(7204133, 'gyakufunsha', '31-40', 'SHOP14|PRD_027|ITMT_FIBER_3'),
    'HARATSUKA Gyaku-Funsha - Wool': LetItDieLocationData(7204134, 'gyakufunsha', '31-40', 'SHOP14|PRD_028|ITMT_FIBER_4'),
    'HARATSUKA Gyaku-Funsha - Silk': LetItDieLocationData(7204135, 'gyakufunsha', '31-40', 'SHOP14|PRD_029|ITMT_FIBER_5'),
    'HARATSUKA Gyaku-Funsha - D.O.D. ARMS Red Metal': LetItDieLocationData(7204136, 'gyakufunsha', '31-40', 'SHOP14|PRD_033|ITMT_STONE_DIY_4'),
    'HARATSUKA Gyaku-Funsha - War Ensemble Red Metal': LetItDieLocationData(7204137, 'gyakufunsha', '31-40', 'SHOP14|PRD_037|ITMT_STONE_MIL_4'),
    'HARATSUKA Gyaku-Funsha - Candle Wolf Red Metal': LetItDieLocationData(7204138, 'gyakufunsha', '31-40', 'SHOP14|PRD_041|ITMT_STONE_FAN_4'),
    'HARATSUKA Gyaku-Funsha - M.I.L.K. Red Metal': LetItDieLocationData(7204139, 'gyakufunsha', '31-40', 'SHOP14|PRD_045|ITMT_STONE_SPO_4'),
    'HARATSUKA Gyaku-Funsha - Scratch Metal': LetItDieLocationData(7204140, 'gyakufunsha', '31-40', 'SHOP14|PRD_046|ITMT_STONE_TBR_1'),
    'HARATSUKA Gyaku-Funsha - Bullet Metal': LetItDieLocationData(7204141, 'gyakufunsha', '31-40', 'SHOP14|PRD_047|ITMT_STONE_TBR_2'),
    'HARATSUKA Gyaku-Funsha - Hovering Metal': LetItDieLocationData(7204142, 'gyakufunsha', '31-40', 'SHOP14|PRD_048|ITMT_STONE_TBR_3'),
    'HARATSUKA Gyaku-Funsha - Bone Metal': LetItDieLocationData(7204143, 'gyakufunsha', '31-40', 'SHOP14|PRD_049|ITMT_STONE_TBR_4'),
    'HARATSUKA Gyaku-Funsha - Reversal Metal': LetItDieLocationData(7204144, 'gyakufunsha', '31-40', 'SHOP14|PRD_050|ITMT_STONE_TBR_5'),
    'HARATSUKA Gyaku-Funsha - Blueprint - Masamune Blade': LetItDieLocationData(7204145, 'gyakufunsha', '31-40', 'SHOP14|PRD_061|ITMP_ARM_WP016_001'),
    'HARATSUKA Gyaku-Funsha - Blueprint - Iron Eagle Head': LetItDieLocationData(7204146, 'gyakufunsha', '31-40', 'SHOP14|PRD_116|ITMP_MIL_HEAD_011'),
    'HARATSUKA Gyaku-Funsha - Blueprint - Power Stomper Mask': LetItDieLocationData(7204147, 'gyakufunsha', '31-40', 'SHOP14|PRD_125|ITMP_DIY_HEAD_015'),
    'HARATSUKA Gyaku-Funsha - Blueprint - Paladin Helmet': LetItDieLocationData(7204148, 'gyakufunsha', '31-40', 'SHOP14|PRD_126|ITMP_FAN_HEAD_015'),
    'HARATSUKA Gyaku-Funsha - Blueprint - Iron Eagle Body': LetItDieLocationData(7204149, 'gyakufunsha', '31-40', 'SHOP14|PRD_156|ITMP_MIL_TOPS_011'),
    'HARATSUKA Gyaku-Funsha - Blueprint - Power Stomper Body': LetItDieLocationData(7204150, 'gyakufunsha', '31-40', 'SHOP14|PRD_165|ITMP_DIY_TOPS_015'),
    'HARATSUKA Gyaku-Funsha - Blueprint - Paladin Armor': LetItDieLocationData(7204151, 'gyakufunsha', '31-40', 'SHOP14|PRD_166|ITMP_FAN_TOPS_015'),
    'HARATSUKA Gyaku-Funsha - Blueprint - Iron Eagle Pants': LetItDieLocationData(7204152, 'gyakufunsha', '31-40', 'SHOP14|PRD_196|ITMP_MIL_BTM_011'),
    'HARATSUKA Gyaku-Funsha - Blueprint - Power Stomper Pants': LetItDieLocationData(7204153, 'gyakufunsha', '31-40', 'SHOP14|PRD_205|ITMP_DIY_BTM_015'),
    'HARATSUKA Gyaku-Funsha - Blueprint - Paladin Leggings': LetItDieLocationData(7204154, 'gyakufunsha', '31-40', 'SHOP14|PRD_206|ITMP_FAN_BTM_015'),
}

BLUEPRINT_LOCATIONS = {
    'Tower Blueprint - Apocalyptic Hockey Stick': LetItDieLocationData(7205001, 'blueprint', '01-10', 'tower_chest|BLUEPRINT_GROUP_54|ITMP_ARM_WP043_001'),
    'Tower Blueprint - Buzzsaw Knuckles': LetItDieLocationData(7205002, 'blueprint', '01-10', 'tower_chest|BLUEPRINT_GROUP_53|ITMP_ARM_WP006_001'),
    'Tower Blueprint - Combat Pickaxe': LetItDieLocationData(7205003, 'blueprint', '01-10', 'tower_chest|BLUEPRINT_GROUP_52|ITMP_ARM_WP012_001'),
    'Tower Blueprint - DIY Attack Coat': LetItDieLocationData(7205004, 'blueprint', '01-10', 'tower_chest|BLUEPRINT_GROUP_56|ITMP_DIY_TOPS_001'),
    'Tower Blueprint - DIY Attack Head': LetItDieLocationData(7205005, 'blueprint', '01-10', 'tower_chest|BLUEPRINT_GROUP_56|ITMP_DIY_HEAD_001'),
    'Tower Blueprint - DIY Attack Pants': LetItDieLocationData(7205006, 'blueprint', '01-10', 'tower_chest|BLUEPRINT_GROUP_56|ITMP_DIY_BTM_001'),
    'Tower Blueprint - Dark Ryback Body': LetItDieLocationData(7205007, 'blueprint', '01-10', 'tower_chest|BLUEPRINT_GROUP_56|ITMP_MIL_TOPS_003'),
    'Tower Blueprint - Dark Ryback Mask': LetItDieLocationData(7205008, 'blueprint', '01-10', 'tower_chest|BLUEPRINT_GROUP_56|ITMP_MIL_HEAD_003'),
    'Tower Blueprint - Dark Ryback Pants': LetItDieLocationData(7205009, 'blueprint', '01-10', 'tower_chest|BLUEPRINT_GROUP_56|ITMP_MIL_BTM_003'),
    'Tower Blueprint - Doctor Drill Body': LetItDieLocationData(7205010, 'blueprint', '01-10', 'tower_chest|BLUEPRINT_GROUP_57|ITMP_DIY_TOPS_003'),
    'Tower Blueprint - Doctor Drill Mask': LetItDieLocationData(7205011, 'blueprint', '01-10', 'tower_chest|BLUEPRINT_GROUP_57|ITMP_DIY_HEAD_003'),
    'Tower Blueprint - Doctor Drill Pants': LetItDieLocationData(7205012, 'blueprint', '01-10', 'tower_chest|BLUEPRINT_GROUP_57|ITMP_DIY_BTM_003'),
    'Tower Blueprint - Fireworks Launcher': LetItDieLocationData(7205013, 'blueprint', '01-10', 'tower_chest|BLUEPRINT_GROUP_52|ITMP_ARM_WP044_001'),
    'Tower Blueprint - Glinty Magnum': LetItDieLocationData(7205014, 'blueprint', '01-10', 'tower_chest|BLUEPRINT_GROUP_53|ITMP_ARM_WP017_001'),
    'Tower Blueprint - Guerrilla Blaster Body': LetItDieLocationData(7205015, 'blueprint', '01-10', 'tower_chest|BLUEPRINT_GROUP_57|ITMP_MIL_TOPS_019'),
    'Tower Blueprint - Guerrilla Blaster Head': LetItDieLocationData(7205016, 'blueprint', '01-10', 'tower_chest|BLUEPRINT_GROUP_57|ITMP_MIL_HEAD_019'),
    'Tower Blueprint - Guerrilla Blaster Pants': LetItDieLocationData(7205017, 'blueprint', '01-10', 'tower_chest|BLUEPRINT_GROUP_57|ITMP_MIL_BTM_019'),
    'Tower Blueprint - Heavy Hitter Body': LetItDieLocationData(7205018, 'blueprint', '01-10', 'tower_chest|BLUEPRINT_GROUP_57|ITMP_SPO_TOPS_009'),
    'Tower Blueprint - Heavy Hitter Head': LetItDieLocationData(7205019, 'blueprint', '01-10', 'tower_chest|BLUEPRINT_GROUP_57|ITMP_SPO_HEAD_009'),
    'Tower Blueprint - Heavy Hitter Pants': LetItDieLocationData(7205020, 'blueprint', '01-10', 'tower_chest|BLUEPRINT_GROUP_57|ITMP_SPO_BTM_009'),
    'Tower Blueprint - Iron Hammer': LetItDieLocationData(7205021, 'blueprint', '01-10', 'tower_chest|BLUEPRINT_GROUP_51|ITMP_ARM_WP011_001'),
    'Tower Blueprint - Jungle Machete': LetItDieLocationData(7205022, 'blueprint', '01-10', 'tower_chest|BLUEPRINT_GROUP_53|ITMP_ARM_WP001_001'),
    'Tower Blueprint - Metal Bat': LetItDieLocationData(7205023, 'blueprint', '01-10', 'tower_chest|BLUEPRINT_GROUP_51|ITMP_ARM_WP005_001'),
    'Tower Blueprint - Red Hot Iron': LetItDieLocationData(7205024, 'blueprint', '01-10', 'tower_chest|BLUEPRINT_GROUP_54|ITMP_ARM_WP037_001'),
    'Tower Blueprint - Road Shocker Coat': LetItDieLocationData(7205025, 'blueprint', '01-10', 'tower_chest|BLUEPRINT_GROUP_56|ITMP_DIY_TOPS_019'),
    'Tower Blueprint - Road Shocker Head': LetItDieLocationData(7205026, 'blueprint', '01-10', 'tower_chest|BLUEPRINT_GROUP_56|ITMP_DIY_HEAD_019'),
    'Tower Blueprint - Road Shocker Pants': LetItDieLocationData(7205027, 'blueprint', '01-10', 'tower_chest|BLUEPRINT_GROUP_56|ITMP_DIY_BTM_019'),
    'Tower Blueprint - Robber Crossbow': LetItDieLocationData(7205028, 'blueprint', '01-10', 'tower_chest|BLUEPRINT_GROUP_51|ITMP_ARM_WP004_001'),
    'Tower Blueprint - Rogue Armor': LetItDieLocationData(7205029, 'blueprint', '01-10', 'tower_chest|BLUEPRINT_GROUP_57|ITMP_FAN_TOPS_009'),
    'Tower Blueprint - Rogue Helmet': LetItDieLocationData(7205030, 'blueprint', '01-10', 'tower_chest|BLUEPRINT_GROUP_57|ITMP_FAN_HEAD_009'),
    'Tower Blueprint - Rogue Leggings': LetItDieLocationData(7205031, 'blueprint', '01-10', 'tower_chest|BLUEPRINT_GROUP_57|ITMP_FAN_BTM_009'),
    "Tower Blueprint - Special Forces' Beret": LetItDieLocationData(7205032, 'blueprint', '01-10', 'tower_chest|BLUEPRINT_GROUP_56|ITMP_MIL_HEAD_009'),
    "Tower Blueprint - Special Forces' Pants": LetItDieLocationData(7205033, 'blueprint', '01-10', 'tower_chest|BLUEPRINT_GROUP_56|ITMP_MIL_BTM_009'),
    "Tower Blueprint - Special Forces' Vest": LetItDieLocationData(7205034, 'blueprint', '01-10', 'tower_chest|BLUEPRINT_GROUP_56|ITMP_MIL_TOPS_009'),
    'Tower Blueprint - Steel Soldier Apron': LetItDieLocationData(7205035, 'blueprint', '01-10', 'tower_chest|BLUEPRINT_GROUP_57|ITMP_DIY_TOPS_011'),
    'Tower Blueprint - Steel Soldier Mask': LetItDieLocationData(7205036, 'blueprint', '01-10', 'tower_chest|BLUEPRINT_GROUP_57|ITMP_DIY_HEAD_011'),
    'Tower Blueprint - Steel Soldier Pants': LetItDieLocationData(7205037, 'blueprint', '01-10', 'tower_chest|BLUEPRINT_GROUP_57|ITMP_DIY_BTM_011'),
    'Tower Blueprint - Texas Farmer Coat': LetItDieLocationData(7205038, 'blueprint', '01-10', 'tower_chest|BLUEPRINT_GROUP_57|ITMP_DIY_TOPS_017'),
    'Tower Blueprint - Texas Farmer Mask': LetItDieLocationData(7205039, 'blueprint', '01-10', 'tower_chest|BLUEPRINT_GROUP_57|ITMP_DIY_HEAD_017'),
    'Tower Blueprint - Texas Farmer Pants': LetItDieLocationData(7205040, 'blueprint', '01-10', 'tower_chest|BLUEPRINT_GROUP_57|ITMP_DIY_BTM_017'),
    'Tower Blueprint - Trucker Apron': LetItDieLocationData(7205041, 'blueprint', '01-10', 'tower_chest|BLUEPRINT_GROUP_56|ITMP_DIY_TOPS_009'),
    'Tower Blueprint - Trucker Hat': LetItDieLocationData(7205042, 'blueprint', '01-10', 'tower_chest|BLUEPRINT_GROUP_56|ITMP_DIY_HEAD_009'),
    'Tower Blueprint - Trucker Pants': LetItDieLocationData(7205043, 'blueprint', '01-10', 'tower_chest|BLUEPRINT_GROUP_56|ITMP_DIY_BTM_009'),
    'Charger Blueprint - Apocalyptic Hockey Body': LetItDieLocationData(7205044, 'blueprint', '11-20', 'charger|MODEL_DROP_GEN_01|ITMP_SPO_TOPS_001U'),
    'Charger Blueprint - Apocalyptic Hockey Mask': LetItDieLocationData(7205045, 'blueprint', '11-20', 'charger|MODEL_DROP_GEN_01|ITMP_SPO_HEAD_001U'),
    'Charger Blueprint - Apocalyptic Hockey Pants': LetItDieLocationData(7205046, 'blueprint', '11-20', 'charger|MODEL_DROP_GEN_01|ITMP_SPO_BTM_001U'),
    'Charger Blueprint - Chainsaw Viper': LetItDieLocationData(7205047, 'blueprint', '11-20', 'charger|MODEL_DROP_GEN_01|ITMP_ARM_WP048_001U'),
    'Charger Blueprint - Chemical Agent Body': LetItDieLocationData(7205048, 'blueprint', '11-20', 'charger|MODEL_DROP_GEN_05|ITMP_DIY_TOPS_007U'),
    'Charger Blueprint - Chemical Agent Mask': LetItDieLocationData(7205049, 'blueprint', '11-20', 'charger|MODEL_DROP_GEN_05|ITMP_DIY_HEAD_007U'),
    'Charger Blueprint - Chemical Agent Pants': LetItDieLocationData(7205050, 'blueprint', '11-20', 'charger|MODEL_DROP_GEN_05|ITMP_DIY_BTM_007U'),
    'Charger Blueprint - Drill Arm': LetItDieLocationData(7205051, 'blueprint', '11-20', 'charger|MODEL_DROP_GEN_05|ITMP_ARM_WP036_001U'),
    'Charger Blueprint - Fireball Baton': LetItDieLocationData(7205052, 'blueprint', '11-20', 'charger|MODEL_DROP_GEN_03|ITMP_ARM_WP040_001U'),
    'Charger Blueprint - Happy Wheeler Body': LetItDieLocationData(7205053, 'blueprint', '11-20', 'charger|MODEL_DROP_GEN_03|ITMP_DIY_TOPS_005U'),
    'Charger Blueprint - Happy Wheeler Head': LetItDieLocationData(7205054, 'blueprint', '11-20', 'charger|MODEL_DROP_GEN_03|ITMP_DIY_HEAD_005U'),
    'Charger Blueprint - Happy Wheeler Pants': LetItDieLocationData(7205055, 'blueprint', '11-20', 'charger|MODEL_DROP_GEN_03|ITMP_DIY_BTM_005U'),
    'Tower Blueprint - Assault Force Body': LetItDieLocationData(7205056, 'blueprint', '11-20', 'tower_chest|BLUEPRINT_GROUP_65|ITMP_MIL_TOPS_001'),
    'Tower Blueprint - Assault Force Head': LetItDieLocationData(7205057, 'blueprint', '11-20', 'tower_chest|BLUEPRINT_GROUP_65|ITMP_MIL_HEAD_001'),
    'Tower Blueprint - Assault Force Pants': LetItDieLocationData(7205058, 'blueprint', '11-20', 'tower_chest|BLUEPRINT_GROUP_65|ITMP_MIL_BTM_001'),
    'Tower Blueprint - Barrett Punisher Body': LetItDieLocationData(7205059, 'blueprint', '11-20', 'tower_chest|BLUEPRINT_GROUP_66|ITMP_MIL_TOPS_015'),
    'Tower Blueprint - Barrett Punisher Head': LetItDieLocationData(7205060, 'blueprint', '11-20', 'tower_chest|BLUEPRINT_GROUP_66|ITMP_MIL_HEAD_015'),
    'Tower Blueprint - Barrett Punisher Pants': LetItDieLocationData(7205061, 'blueprint', '11-20', 'tower_chest|BLUEPRINT_GROUP_66|ITMP_MIL_BTM_015'),
    'Tower Blueprint - Butterfly Knife': LetItDieLocationData(7205062, 'blueprint', '11-20', 'tower_chest|BLUEPRINT_GROUP_60|ITMP_ARM_WP002_001'),
    'Tower Blueprint - Combat Diver Body': LetItDieLocationData(7205063, 'blueprint', '11-20', 'tower_chest|BLUEPRINT_GROUP_67|ITMP_MIL_TOPS_017'),
    'Tower Blueprint - Combat Diver Head': LetItDieLocationData(7205064, 'blueprint', '11-20', 'tower_chest|BLUEPRINT_GROUP_67|ITMP_MIL_HEAD_017'),
    'Tower Blueprint - Combat Diver Pants': LetItDieLocationData(7205065, 'blueprint', '11-20', 'tower_chest|BLUEPRINT_GROUP_67|ITMP_MIL_BTM_017'),
    'Tower Blueprint - DUKE-02 Sniper Rifle': LetItDieLocationData(7205066, 'blueprint', '11-20', 'tower_chest|BLUEPRINT_GROUP_63|ITMP_ARM_WP025_001'),
    'Tower Blueprint - FFWF-103 Flamethrower': LetItDieLocationData(7205067, 'blueprint', '11-20', 'tower_chest|BLUEPRINT_GROUP_64|ITMP_ARM_WP007_001'),
    'Tower Blueprint - Iron Claw': LetItDieLocationData(7205068, 'blueprint', '11-20', 'tower_chest|BLUEPRINT_GROUP_63|ITMP_ARM_WP020_001'),
    'Tower Blueprint - KAMAS-A1 Assault Rifle': LetItDieLocationData(7205069, 'blueprint', '11-20', 'tower_chest|BLUEPRINT_GROUP_60|ITMP_ARM_WP031_001'),
    "Tower Blueprint - Knight's Armor": LetItDieLocationData(7205070, 'blueprint', '11-20', 'tower_chest|BLUEPRINT_GROUP_66|ITMP_FAN_TOPS_001'),
    "Tower Blueprint - Knight's Helm": LetItDieLocationData(7205071, 'blueprint', '11-20', 'tower_chest|BLUEPRINT_GROUP_66|ITMP_FAN_HEAD_001'),
    "Tower Blueprint - Knight's Leggings": LetItDieLocationData(7205072, 'blueprint', '11-20', 'tower_chest|BLUEPRINT_GROUP_66|ITMP_FAN_BTM_001'),
    'Tower Blueprint - Longsword': LetItDieLocationData(7205073, 'blueprint', '11-20', 'tower_chest|BLUEPRINT_GROUP_62|ITMP_ARM_WP019_001'),
    'Tower Blueprint - Nail Gun': LetItDieLocationData(7205074, 'blueprint', '11-20', 'tower_chest|BLUEPRINT_GROUP_62|ITMP_ARM_WP032_001'),
    'Tower Blueprint - Night Scout Body': LetItDieLocationData(7205075, 'blueprint', '11-20', 'tower_chest|BLUEPRINT_GROUP_66|ITMP_MIL_TOPS_007'),
    'Tower Blueprint - Night Scout Head': LetItDieLocationData(7205076, 'blueprint', '11-20', 'tower_chest|BLUEPRINT_GROUP_66|ITMP_MIL_HEAD_007'),
    'Tower Blueprint - Night Scout Pants': LetItDieLocationData(7205077, 'blueprint', '11-20', 'tower_chest|BLUEPRINT_GROUP_66|ITMP_MIL_BTM_007'),
    'Tower Blueprint - Phantom Soldier Body': LetItDieLocationData(7205078, 'blueprint', '11-20', 'tower_chest|BLUEPRINT_GROUP_65|ITMP_MIL_TOPS_005'),
    'Tower Blueprint - Phantom Soldier Head': LetItDieLocationData(7205079, 'blueprint', '11-20', 'tower_chest|BLUEPRINT_GROUP_65|ITMP_MIL_HEAD_005'),
    'Tower Blueprint - Phantom Soldier Pants': LetItDieLocationData(7205080, 'blueprint', '11-20', 'tower_chest|BLUEPRINT_GROUP_65|ITMP_MIL_BTM_005'),
    'Tower Blueprint - Pitbull Shotgun': LetItDieLocationData(7205081, 'blueprint', '11-20', 'tower_chest|BLUEPRINT_GROUP_61|ITMP_ARM_WP021_001'),
    "Tower Blueprint - Priest's Coat": LetItDieLocationData(7205082, 'blueprint', '11-20', 'tower_chest|BLUEPRINT_GROUP_65|ITMP_FAN_TOPS_017'),
    "Tower Blueprint - Priest's Cowl": LetItDieLocationData(7205083, 'blueprint', '11-20', 'tower_chest|BLUEPRINT_GROUP_65|ITMP_FAN_HEAD_017'),
    "Tower Blueprint - Priest's Leggings": LetItDieLocationData(7205084, 'blueprint', '11-20', 'tower_chest|BLUEPRINT_GROUP_65|ITMP_FAN_BTM_017'),
    'Tower Blueprint - Sengoku Armor': LetItDieLocationData(7205085, 'blueprint', '11-20', 'tower_chest|BLUEPRINT_GROUP_66|ITMP_FAN_TOPS_011'),
    'Tower Blueprint - Sengoku Helmet': LetItDieLocationData(7205086, 'blueprint', '11-20', 'tower_chest|BLUEPRINT_GROUP_66|ITMP_FAN_HEAD_011'),
    'Tower Blueprint - Sengoku Leggings': LetItDieLocationData(7205087, 'blueprint', '11-20', 'tower_chest|BLUEPRINT_GROUP_66|ITMP_FAN_BTM_011'),
    'Tower Blueprint - Steel Axe': LetItDieLocationData(7205088, 'blueprint', '11-20', 'tower_chest|BLUEPRINT_GROUP_61|ITMP_ARM_WP003_001'),
    'Tower Blueprint - Steel Tribe Body': LetItDieLocationData(7205089, 'blueprint', '11-20', 'tower_chest|BLUEPRINT_GROUP_65|ITMP_DIY_TOPS_013'),
    'Tower Blueprint - Steel Tribe Mask': LetItDieLocationData(7205090, 'blueprint', '11-20', 'tower_chest|BLUEPRINT_GROUP_65|ITMP_DIY_HEAD_013'),
    'Tower Blueprint - Steel Tribe Pants': LetItDieLocationData(7205091, 'blueprint', '11-20', 'tower_chest|BLUEPRINT_GROUP_65|ITMP_DIY_BTM_013'),
    'Tower Blueprint - Tactical Shovel': LetItDieLocationData(7205092, 'blueprint', '11-20', 'tower_chest|BLUEPRINT_GROUP_64|ITMP_ARM_WP038_001'),
    'Charger Blueprint - Blitz Bowler Body': LetItDieLocationData(7205093, 'blueprint', '21-30', 'charger|MODEL_DROP_GEN_06|ITMP_SPO_TOPS_013U'),
    'Charger Blueprint - Blitz Bowler Head': LetItDieLocationData(7205094, 'blueprint', '21-30', 'charger|MODEL_DROP_GEN_06|ITMP_SPO_HEAD_013U'),
    'Charger Blueprint - Blitz Bowler Pants': LetItDieLocationData(7205095, 'blueprint', '21-30', 'charger|MODEL_DROP_GEN_06|ITMP_SPO_BTM_013U'),
    'Charger Blueprint - Lightning Wand': LetItDieLocationData(7205096, 'blueprint', '21-30', 'charger|MODEL_DROP_GEN_04|ITMP_ARM_WP047_001U'),
    'Charger Blueprint - M-404 Rocket Launcher': LetItDieLocationData(7205097, 'blueprint', '21-30', 'charger|MODEL_DROP_GEN_02|ITMP_ARM_WP045_001U'),
    'Charger Blueprint - Silent Sniper Body': LetItDieLocationData(7205098, 'blueprint', '21-30', 'charger|MODEL_DROP_GEN_02|ITMP_MIL_TOPS_013U'),
    'Charger Blueprint - Silent Sniper Head': LetItDieLocationData(7205099, 'blueprint', '21-30', 'charger|MODEL_DROP_GEN_02|ITMP_MIL_HEAD_013U'),
    'Charger Blueprint - Silent Sniper Pants': LetItDieLocationData(7205100, 'blueprint', '21-30', 'charger|MODEL_DROP_GEN_02|ITMP_MIL_BTM_013U'),
    'Charger Blueprint - Stun Rod': LetItDieLocationData(7205101, 'blueprint', '21-30', 'charger|MODEL_DROP_GEN_06|ITMP_ARM_WP018_001U'),
    'Charger Blueprint - Warrior Armor': LetItDieLocationData(7205102, 'blueprint', '21-30', 'charger|MODEL_DROP_GEN_04|ITMP_FAN_TOPS_019U'),
    'Charger Blueprint - Warrior Helmet': LetItDieLocationData(7205103, 'blueprint', '21-30', 'charger|MODEL_DROP_GEN_04|ITMP_FAN_HEAD_019U'),
    'Charger Blueprint - Warrior Leggings': LetItDieLocationData(7205104, 'blueprint', '21-30', 'charger|MODEL_DROP_GEN_04|ITMP_FAN_BTM_019U'),
    'Tower Blueprint - Agamemnon Leggings': LetItDieLocationData(7205105, 'blueprint', '21-30', 'tower_chest|BLUEPRINT_GROUP_74|ITMP_FAN_BTM_003'),
    'Tower Blueprint - Agamemnon Mail': LetItDieLocationData(7205106, 'blueprint', '21-30', 'tower_chest|BLUEPRINT_GROUP_74|ITMP_FAN_TOPS_003'),
    'Tower Blueprint - Agamemnon Mask': LetItDieLocationData(7205107, 'blueprint', '21-30', 'tower_chest|BLUEPRINT_GROUP_74|ITMP_FAN_HEAD_003'),
    'Tower Blueprint - Bloody Pitching Machine': LetItDieLocationData(7205108, 'blueprint', '21-30', 'tower_chest|BLUEPRINT_GROUP_69|ITMP_ARM_WP028_001'),
    'Tower Blueprint - Bowling Stomper': LetItDieLocationData(7205109, 'blueprint', '21-30', 'tower_chest|BLUEPRINT_GROUP_72|ITMP_ARM_WP035_001'),
    'Tower Blueprint - Clay Figurine Armor': LetItDieLocationData(7205110, 'blueprint', '21-30', 'tower_chest|BLUEPRINT_GROUP_75|ITMP_FAN_TOPS_007'),
    'Tower Blueprint - Clay Figurine Helmet': LetItDieLocationData(7205111, 'blueprint', '21-30', 'tower_chest|BLUEPRINT_GROUP_75|ITMP_FAN_HEAD_007'),
    'Tower Blueprint - Clay Figurine Leggings': LetItDieLocationData(7205112, 'blueprint', '21-30', 'tower_chest|BLUEPRINT_GROUP_75|ITMP_FAN_BTM_007'),
    'Tower Blueprint - Cleaver Saber': LetItDieLocationData(7205113, 'blueprint', '21-30', 'tower_chest|BLUEPRINT_GROUP_69|ITMP_ARM_WP026_001'),
    'Tower Blueprint - Cyclone Shuriken': LetItDieLocationData(7205114, 'blueprint', '21-30', 'tower_chest|BLUEPRINT_GROUP_73|ITMP_ARM_WP039_001'),
    'Tower Blueprint - Evil Wizard Coat': LetItDieLocationData(7205115, 'blueprint', '21-30', 'tower_chest|BLUEPRINT_GROUP_76|ITMP_FAN_TOPS_013'),
    'Tower Blueprint - Evil Wizard Cowl': LetItDieLocationData(7205116, 'blueprint', '21-30', 'tower_chest|BLUEPRINT_GROUP_76|ITMP_FAN_HEAD_013'),
    'Tower Blueprint - Evil Wizard Leggings': LetItDieLocationData(7205117, 'blueprint', '21-30', 'tower_chest|BLUEPRINT_GROUP_76|ITMP_FAN_BTM_013'),
    'Tower Blueprint - Fencing Armor': LetItDieLocationData(7205118, 'blueprint', '21-30', 'tower_chest|BLUEPRINT_GROUP_76|ITMP_FAN_TOPS_005'),
    'Tower Blueprint - Fencing Helmet': LetItDieLocationData(7205119, 'blueprint', '21-30', 'tower_chest|BLUEPRINT_GROUP_76|ITMP_FAN_HEAD_005'),
    'Tower Blueprint - Fencing Leggings': LetItDieLocationData(7205120, 'blueprint', '21-30', 'tower_chest|BLUEPRINT_GROUP_76|ITMP_FAN_BTM_005'),
    'Tower Blueprint - Flame Wand': LetItDieLocationData(7205121, 'blueprint', '21-30', 'tower_chest|BLUEPRINT_GROUP_72|ITMP_ARM_WP029_001'),
    'Tower Blueprint - Hard Puncher Body': LetItDieLocationData(7205122, 'blueprint', '21-30', 'tower_chest|BLUEPRINT_GROUP_74|ITMP_SPO_TOPS_011'),
    'Tower Blueprint - Hard Puncher Head': LetItDieLocationData(7205123, 'blueprint', '21-30', 'tower_chest|BLUEPRINT_GROUP_74|ITMP_SPO_HEAD_011'),
    'Tower Blueprint - Hard Puncher Pants': LetItDieLocationData(7205124, 'blueprint', '21-30', 'tower_chest|BLUEPRINT_GROUP_74|ITMP_SPO_BTM_011'),
    'Tower Blueprint - Motor Psycho': LetItDieLocationData(7205125, 'blueprint', '21-30', 'tower_chest|BLUEPRINT_GROUP_71|ITMP_ARM_WP041_001'),
    'Tower Blueprint - Splatter 13 Body': LetItDieLocationData(7205126, 'blueprint', '21-30', 'tower_chest|BLUEPRINT_GROUP_75|ITMP_SPO_TOPS_019'),
    'Tower Blueprint - Splatter 13 Boots': LetItDieLocationData(7205127, 'blueprint', '21-30', 'tower_chest|BLUEPRINT_GROUP_75|ITMP_SPO_BTM_019'),
    'Tower Blueprint - Splatter 13 Head': LetItDieLocationData(7205128, 'blueprint', '21-30', 'tower_chest|BLUEPRINT_GROUP_75|ITMP_SPO_HEAD_019'),
    'Tower Blueprint - Striker Flail': LetItDieLocationData(7205129, 'blueprint', '21-30', 'tower_chest|BLUEPRINT_GROUP_73|ITMP_ARM_WP024_001'),
    'Tower Blueprint - Welding Gun': LetItDieLocationData(7205130, 'blueprint', '21-30', 'tower_chest|BLUEPRINT_GROUP_70|ITMP_ARM_WP034_001'),
    'Tower Blueprint - Cycle Madness Body': LetItDieLocationData(7205131, 'blueprint', '31-40', 'tower_chest|BLUEPRINT_GROUP_85|ITMP_SPO_TOPS_015'),
    'Tower Blueprint - Cycle Madness Head': LetItDieLocationData(7205132, 'blueprint', '31-40', 'tower_chest|BLUEPRINT_GROUP_85|ITMP_SPO_HEAD_015'),
    'Tower Blueprint - Cycle Madness Pants': LetItDieLocationData(7205133, 'blueprint', '31-40', 'tower_chest|BLUEPRINT_GROUP_85|ITMP_SPO_BTM_015'),
    'Tower Blueprint - Hunting Bow': LetItDieLocationData(7205134, 'blueprint', '31-40', 'tower_chest|BLUEPRINT_GROUP_81|ITMP_ARM_WP046_001'),
    'Tower Blueprint - Iron Eagle Body': LetItDieLocationData(7205135, 'blueprint', '31-40', 'tower_chest|BLUEPRINT_GROUP_84|ITMP_MIL_TOPS_011'),
    'Tower Blueprint - Iron Eagle Head': LetItDieLocationData(7205136, 'blueprint', '31-40', 'tower_chest|BLUEPRINT_GROUP_84|ITMP_MIL_HEAD_011'),
    'Tower Blueprint - Iron Eagle Pants': LetItDieLocationData(7205137, 'blueprint', '31-40', 'tower_chest|BLUEPRINT_GROUP_84|ITMP_MIL_BTM_011'),
    'Tower Blueprint - Kendo Body': LetItDieLocationData(7205138, 'blueprint', '31-40', 'tower_chest|BLUEPRINT_GROUP_85|ITMP_SPO_TOPS_007'),
    'Tower Blueprint - Kendo Mask': LetItDieLocationData(7205139, 'blueprint', '31-40', 'tower_chest|BLUEPRINT_GROUP_85|ITMP_SPO_HEAD_007'),
    'Tower Blueprint - Kendo Pants': LetItDieLocationData(7205140, 'blueprint', '31-40', 'tower_chest|BLUEPRINT_GROUP_85|ITMP_SPO_BTM_007'),
    'Tower Blueprint - Killer Wrestler Body': LetItDieLocationData(7205141, 'blueprint', '31-40', 'tower_chest|BLUEPRINT_GROUP_83|ITMP_SPO_TOPS_005'),
    'Tower Blueprint - Killer Wrestler Head': LetItDieLocationData(7205142, 'blueprint', '31-40', 'tower_chest|BLUEPRINT_GROUP_83|ITMP_SPO_HEAD_005'),
    'Tower Blueprint - Killer Wrestler Pants': LetItDieLocationData(7205143, 'blueprint', '31-40', 'tower_chest|BLUEPRINT_GROUP_83|ITMP_SPO_BTM_005'),
    'Tower Blueprint - Knight’s Lance': LetItDieLocationData(7205144, 'blueprint', '31-40', 'tower_chest|BLUEPRINT_GROUP_80|ITMP_ARM_WP013_001'),
    'Tower Blueprint - Loaded Glove': LetItDieLocationData(7205145, 'blueprint', '31-40', 'tower_chest|BLUEPRINT_GROUP_81|ITMP_ARM_WP030_001'),
    'Tower Blueprint - Masamune Blade': LetItDieLocationData(7205146, 'blueprint', '31-40', 'tower_chest|BLUEPRINT_GROUP_79|ITMP_ARM_WP016_001'),
    'Tower Blueprint - Motocross Head': LetItDieLocationData(7205147, 'blueprint', '31-40', 'tower_chest|BLUEPRINT_GROUP_83|ITMP_SPO_HEAD_003'),
    'Tower Blueprint - Motocross Rider Body': LetItDieLocationData(7205148, 'blueprint', '31-40', 'tower_chest|BLUEPRINT_GROUP_83|ITMP_SPO_TOPS_003'),
    'Tower Blueprint - Motocross Rider Pants': LetItDieLocationData(7205149, 'blueprint', '31-40', 'tower_chest|BLUEPRINT_GROUP_83|ITMP_SPO_BTM_003'),
    'Tower Blueprint - Paladin Armor': LetItDieLocationData(7205150, 'blueprint', '31-40', 'tower_chest|BLUEPRINT_GROUP_84|ITMP_FAN_TOPS_015'),
    'Tower Blueprint - Paladin Helmet': LetItDieLocationData(7205151, 'blueprint', '31-40', 'tower_chest|BLUEPRINT_GROUP_84|ITMP_FAN_HEAD_015'),
    'Tower Blueprint - Paladin Leggings': LetItDieLocationData(7205152, 'blueprint', '31-40', 'tower_chest|BLUEPRINT_GROUP_84|ITMP_FAN_BTM_015'),
    'Tower Blueprint - Pork Chopper': LetItDieLocationData(7205153, 'blueprint', '31-40', 'tower_chest|BLUEPRINT_GROUP_78|ITMP_ARM_WP042_001'),
    'Tower Blueprint - Power Stomper Body': LetItDieLocationData(7205154, 'blueprint', '31-40', 'tower_chest|BLUEPRINT_GROUP_83|ITMP_DIY_TOPS_015'),
    'Tower Blueprint - Power Stomper Mask': LetItDieLocationData(7205155, 'blueprint', '31-40', 'tower_chest|BLUEPRINT_GROUP_83|ITMP_DIY_HEAD_015'),
    'Tower Blueprint - Power Stomper Pants': LetItDieLocationData(7205156, 'blueprint', '31-40', 'tower_chest|BLUEPRINT_GROUP_83|ITMP_DIY_BTM_015'),
    'Tower Blueprint - Swimming Master Body': LetItDieLocationData(7205157, 'blueprint', '31-40', 'tower_chest|BLUEPRINT_GROUP_85|ITMP_SPO_TOPS_017'),
    'Tower Blueprint - Swimming Master Head': LetItDieLocationData(7205158, 'blueprint', '31-40', 'tower_chest|BLUEPRINT_GROUP_85|ITMP_SPO_HEAD_017'),
    'Tower Blueprint - Swimming Master Pants': LetItDieLocationData(7205159, 'blueprint', '31-40', 'tower_chest|BLUEPRINT_GROUP_85|ITMP_SPO_BTM_017'),
}

FIXED_LOCATIONS = {**ROOM_VISIT_LOCATIONS, **HATER_LOCATIONS, **MINIBOSS_LOCATIONS,
    **MUSHROOM_CLUB_LOCATIONS, **GYAKUFUNSHA_LOCATIONS, **BLUEPRINT_LOCATIONS}
assert len(FIXED_LOCATIONS) == FIXED_LOCATION_COUNT

SCREAMER_ZONES = ('01-10', '11-20', '21-30', '31-40')
SCREAMER_LOCATIONS: Dict[str, LetItDieLocationData] = {}
for zone_index, zone in enumerate(SCREAMER_ZONES):
    for index in range(1, MAX_SCREAMER_CHECKS_PER_ZONE + 1):
        name = f'Screamer {zone} #{index:04d}'
        SCREAMER_LOCATIONS[name] = LetItDieLocationData(
            screamer_code(zone_index, index), 'screamer', zone, f'{zone}|{index}')

ALL_DECLARED_LOCATIONS = {**FIXED_LOCATIONS, **SCREAMER_LOCATIONS}
location_name_to_id = {name: data.code for name, data in ALL_DECLARED_LOCATIONS.items()}

LOCATION_NAME_GROUPS = {
    "Room Visits": set(ROOM_VISIT_LOCATIONS),
    "Haters": set(HATER_LOCATIONS),
    "Minibosses": set(MINIBOSS_LOCATIONS),
    "Mushroom Club": set(MUSHROOM_CLUB_LOCATIONS),
    "Gyaku-Funsha": set(GYAKUFUNSHA_LOCATIONS),
    "Blueprints": set(BLUEPRINT_LOCATIONS),
    "Screamers": set(SCREAMER_LOCATIONS),
}

def get_screamer_location_names(total_item_count: int) -> list[str]:
    required = max(0, total_item_count - FIXED_LOCATION_COUNT)
    base, remainder = divmod(required, 4)
    result: list[str] = []
    for zone_index, zone in enumerate(SCREAMER_ZONES):
        count = base + (1 if zone_index < remainder else 0)
        if count > MAX_SCREAMER_CHECKS_PER_ZONE:
            raise ValueError(f'Screamer capacity exceeded for {zone}: {count}')
        result.extend(f'Screamer {zone} #{i:04d}' for i in range(1, count + 1))
    return result


# Candidate check catalogue. Legacy IDs remain declared and reserved.
from . import CheckCatalogue

TUBER_LOCATIONS = {}
for family_index, family in enumerate(CheckCatalogue.FAMILIES):
    for version, minimum_goal in enumerate(CheckCatalogue.VERSION_GOALS, 1):
        zone_index = (minimum_goal - 1) // 10
        zone = SCREAMER_ZONES[zone_index]
        for ordinal in range(1, CheckCatalogue.TUBER_CAP + 1):
            name = f'{family} V-{version} #{ordinal:04d}'
            code = CheckCatalogue.TUBER_BASE + family_index * 5000 + (version - 1) * 1000 + ordinal
            TUBER_LOCATIONS[name] = LetItDieLocationData(code, 'tuber', zone, f'{family}|{version}|{ordinal}')

ALL_DECLARED_LOCATIONS.update(TUBER_LOCATIONS)
location_name_to_id.update({name: data.code for name, data in TUBER_LOCATIONS.items()})
LOCATION_NAME_GROUPS['Tubers'] = set(TUBER_LOCATIONS)


CHEST_LOCATIONS = {}
for color_index, color in enumerate(CheckCatalogue.CHEST_COLORS):
    for zone_index, zone in enumerate((*SCREAMER_ZONES,'41-50')):
        for ordinal in range(1, CheckCatalogue.CHEST_CAP + 1):
            name = f'{color} Chest {zone} #{ordinal:04d}'
            code = CheckCatalogue.chest_code(color_index,zone_index,ordinal)
            CHEST_LOCATIONS[name] = LetItDieLocationData(code, 'chest', zone, f'{color}|{zone}|{ordinal}')
ALL_DECLARED_LOCATIONS.update(CHEST_LOCATIONS)
location_name_to_id.update({name: data.code for name, data in CHEST_LOCATIONS.items()})
LOCATION_NAME_GROUPS['Chests'] = set(CHEST_LOCATIONS)


def build_check_catalogue(world):
    rows = [dict(name=name, code=data.code, category=data.category, zone=data.zone, game_id=data.game_id)
            for table in (ROOM_VISIT_LOCATIONS, HATER_LOCATIONS, MINIBOSS_LOCATIONS) for name, data in table.items()]
    quotas = {family: int(getattr(world.options, family.lower() + '_checks').value)
              for family in CheckCatalogue.FAMILIES}
    shop_count = len(getattr(world, 'shop_locations', ()))
    tdm_count = len(world.tdm_locations)
    result = CheckCatalogue.build(rows, int(world.options.goal.tower_floor), max(0, world.generated_item_count - shop_count - tdm_count), quotas,
                                include_visits=True, exclude_forcemen=world.hater_catalogue_version>=2,
                                room_tubers=world.hater_catalogue_version>=3,
                                chest_quotas={c:int(getattr(world.options,c.lower()+'_chest_checks').value)
                                              for c in CheckCatalogue.CHEST_COLORS}
                                if world.hater_catalogue_version>=4 else None,
                                material_quotas={'normal':int(world.options.material_checks.value),
                                                 'rare':int(world.options.rare_material_checks.value),
                                                 'metal':int(world.options.faction_metal_checks.value)}
                                if world.hater_catalogue_version>=5 else None,
                                minimum_screamer_checks_per_band=int(world.options.minimum_screamer_checks_per_band.value)
                                if getattr(world,'generation_schema',2)>=2 else 0,
                                mastery_checks=MasteryCatalogue.checks(world.mastery_policy),
                                hazama_quota=int(world.options.tengoku_hater_checks.value)if world.options.goal.tower_floor>=51 else 0,
                                upper_resources=world.hazama_schema>=2,
                                tengoku_policy=Tengoku.policy(world.options),
                                upper_visits=bool(world.tengoku_visit_schema))
    result['fixed_count'] += tdm_count
    result['item_count'] = world.generated_item_count
    result['filler_count'] = max(0, len(result['checks']) + shop_count + tdm_count - world.generated_item_count)
    return result


# Reserve every possible stable material check ID; active quotas choose a subset.
from .MaterialCatalogue import build as build_material_locations, CAP as MATERIAL_CAP
MATERIAL_LOCATIONS={}
for check in build_material_locations(451,MATERIAL_CAP,MATERIAL_CAP,MATERIAL_CAP):
    MATERIAL_LOCATIONS[check.name]=LetItDieLocationData(check.code,'material','Materials',f'{check.tag}|{check.ordinal}')
if set(location_name_to_id.values()) & {d.code for d in MATERIAL_LOCATIONS.values()}:raise ValueError('Material ID collision')
ALL_DECLARED_LOCATIONS.update(MATERIAL_LOCATIONS)
location_name_to_id.update({name:data.code for name,data in MATERIAL_LOCATIONS.items()})
LOCATION_NAME_GROUPS['Materials']=set(MATERIAL_LOCATIONS)


# These addresses are declared for AP/UT, activated only by shop_sanity.
from .ShopCatalogue import build as build_shop_locations
SHOP_LOCATIONS={row.name:LetItDieLocationData(row.code,'shop','Shops',row.kind+'|'+row.room)
                for row in build_shop_locations(40)}
if set(location_name_to_id.values()) & {row.code for row in SHOP_LOCATIONS.values()}:raise ValueError('Shop location ID collision')
if set(location_name_to_id) & set(SHOP_LOCATIONS):raise ValueError('Shop location name collision')
ALL_DECLARED_LOCATIONS.update(SHOP_LOCATIONS)
location_name_to_id.update({name:row.code for name,row in SHOP_LOCATIONS.items()})
LOCATION_NAME_GROUPS['ShopSanity']=set(SHOP_LOCATIONS)


# Stable addresses for every mastery level; active generation chooses a subset.
from . import MasteryCatalogue
MASTERY_LOCATIONS={MasteryCatalogue.name(f,l):LetItDieLocationData(MasteryCatalogue.code(f,l),'mastery','Mastery',f+'|'+str(l))
                   for f in MasteryCatalogue.data()['families']for l in range(1,21)}
if set(location_name_to_id.values()) & {d.code for d in MASTERY_LOCATIONS.values()}:raise ValueError('Mastery location ID collision')
ALL_DECLARED_LOCATIONS.update(MASTERY_LOCATIONS)
location_name_to_id.update({n:d.code for n,d in MASTERY_LOCATIONS.items()})
LOCATION_NAME_GROUPS['Mastery']=set(MASTERY_LOCATIONS)


# New addresses are reserved without altering any existing generated catalogue.
from .Hazama import data as _hazama_data,hater_code as _hater_code,HATER_CAP
HAZAMA_VISITS={r['name']+' - Visit':LetItDieLocationData(r['code'],'room_visit','41-50',r['floor_id']+'|'+r['area'])for r in _hazama_data()['rooms']}
HAZAMA_HATERS={f'Hater 41-50 #{i:04d}':LetItDieLocationData(_hater_code(i),'hazama_hater','41-50',str(i))for i in range(1,HATER_CAP+1)}
ROOM_VISIT_LOCATIONS.update(HAZAMA_VISITS)
for _table in (HAZAMA_VISITS,HAZAMA_HATERS):
    if set(location_name_to_id.values())&{d.code for d in _table.values()}:raise ValueError('Hazama location ID collision')
    ALL_DECLARED_LOCATIONS.update(_table)
    location_name_to_id.update({name:row.code for name,row in _table.items()})
LOCATION_NAME_GROUPS['41-50 Visits']=set(HAZAMA_VISITS)
LOCATION_NAME_GROUPS['41-50 Haters']=set(HAZAMA_HATERS)

# Stable upper-band declarations; no per-room Hater or visit checks above50.
from . import Tengoku
TENGOKU_LOCATIONS={}
for row in Tengoku.checks(451,dict(schema=1,hater=1000,Red=1000,Silver=1000,Gold=1000,chance=25,pity=False)):
    TENGOKU_LOCATIONS[row['name']]=LetItDieLocationData(row['code'],row['kind'],Tengoku.band_name(row['zone']-5),str(row['ordinal']))
if set(location_name_to_id.values())&{d.code for d in TENGOKU_LOCATIONS.values()}:raise ValueError('Tengoku location ID collision')
ALL_DECLARED_LOCATIONS.update(TENGOKU_LOCATIONS)
location_name_to_id.update({n:d.code for n,d in TENGOKU_LOCATIONS.items()})
LOCATION_NAME_GROUPS['Tengoku']=set(TENGOKU_LOCATIONS)

# Declare per-floor visits separately from the first50-floor route geometry.
TENGOKU_VISITS={row['name']:LetItDieLocationData(row['code'],'room_visit','Tengoku',
    f"HVN_FLR_{row['floor']-50:04d}|{row['area']}")for row in Tengoku.visits(451)}
if set(location_name_to_id.values())&{d.code for d in TENGOKU_VISITS.values()}:raise ValueError('Tengoku visit ID collision')
ALL_DECLARED_LOCATIONS.update(TENGOKU_VISITS)
location_name_to_id.update({n:d.code for n,d in TENGOKU_VISITS.items()})
LOCATION_NAME_GROUPS['Tengoku Visits']=set(TENGOKU_VISITS)


# TDM IDs are independent of tower/death/material wire identities.
from . import TDM
TDM_LOCATIONS={r['name']:LetItDieLocationData(r['code'],r['kind'],'TDM',str(r['value']))for r in TDM.all_checks()}
if set(location_name_to_id)&set(TDM_LOCATIONS)or set(location_name_to_id.values())&{r.code for r in TDM_LOCATIONS.values()}:raise ValueError('TDM location collision')
ALL_DECLARED_LOCATIONS.update(TDM_LOCATIONS)
location_name_to_id.update({name:row.code for name,row in TDM_LOCATIONS.items()})
LOCATION_NAME_GROUPS['TDM']=set(TDM_LOCATIONS)
