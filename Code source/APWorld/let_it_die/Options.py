"""Archipelago options for LET IT DIE."""

from dataclasses import dataclass

from Options import Choice, DefaultOnToggle, PerGameCommonOptions, Range, Toggle, OptionDict
from .StatGains import DEFAULTS as STAT_GAIN_DEFAULTS, normalize as normalize_stat_gains


class ProgressiveStatGains(OptionDict):
    """Direct gains for hp/stm/str/dex/vit/luck, nine values per stat.
    Receipt bands:1-4,5-9,10-14,15-19,20-24,25-29,30-34,35-39,40-44.
    Decimal gains round to nearest integer, ties up. All six rows are required.
    """
    display_name = "Progressive Stat Gains"
    default = STAT_GAIN_DEFAULTS

    def __init__(self,value):
        super().__init__(normalize_stat_gains(value))


class StartingFighterClass(Choice):
    """Fighter class used for the starting fighter."""

    display_name = "Starting Fighter Class"

    option_all_rounder = 0
    option_striker = 1
    option_defender = 2
    option_attacker = 3
    option_shooter = 4
    option_collector = 5
    option_skill_master = 6
    option_lucky_star = 7

    default = 0


class StartingFighterGrade(Range):
    """Grade used for the starting fighter."""

    display_name = "Starting Fighter Grade"
    range_start = 1
    range_end = 9
    default = 6


class StartingHP(Range):
    """Base HP of the starting fighter before Archipelago items are received."""

    display_name = "Starting HP"
    range_start = 1
    range_end = 100000
    default = 200


class StartingSTM(Range):
    """Base stamina of the starting fighter."""

    display_name = "Starting STM"
    range_start = 1
    range_end = 10000
    default = 200


class StartingSTR(Range):
    """Base strength of the starting fighter."""

    display_name = "Starting STR"
    range_start = 0
    range_end = 10000
    default = 10


class StartingDEX(Range):
    """Base dexterity of the starting fighter."""

    display_name = "Starting DEX"
    range_start = 0
    range_end = 10000
    default = 10


class StartingVIT(Range):
    """Base vitality of the starting fighter."""

    display_name = "Starting VIT"
    range_start = 0
    range_end = 10000
    default = 10


class StartingLUK(Range):
    """Base luck of the starting fighter."""

    display_name = "Starting LUK"
    range_start = 0
    range_end = 10000
    default = 10


class StartingSkillSlots(Range):
    """Base number of skill/decal slots."""

    display_name = "Starting Skill Slots"
    range_start = 0
    range_end = 20
    default = 0


class StartingDeathBag(Range):
    """Base Death Bag capacity."""

    display_name = "Starting Death Bag"
    range_start = 1
    range_end = 100
    default = 1


class StartingRageGauge(Range):
    """Base Rage Gauge capacity."""

    display_name = "Starting Rage Gauge"
    range_start = 0
    range_end = 20
    default = 0


# ---------------------------------------------------------------------------
# Progressive item quantities
# ---------------------------------------------------------------------------

class ProgressiveHPQuantity(Range):
    """Number of Progressive HP items placed in the item pool."""

    display_name = "Progressive HP Quantity"
    range_start = 0
    range_end = 44
    default = 30


class ProgressiveSTMQuantity(Range):
    """Number of Progressive STM items placed in the item pool."""

    display_name = "Progressive STM Quantity"
    range_start = 0
    range_end = 44
    default = 30


class ProgressiveSTRQuantity(Range):
    """Number of Progressive STR items placed in the item pool."""

    display_name = "Progressive STR Quantity"
    range_start = 0
    range_end = 44
    default = 30


class ProgressiveDEXQuantity(Range):
    """Number of Progressive DEX items placed in the item pool."""

    display_name = "Progressive DEX Quantity"
    range_start = 0
    range_end = 44
    default = 30


class ProgressiveVITQuantity(Range):
    """Number of Progressive VIT items placed in the item pool."""

    display_name = "Progressive VIT Quantity"
    range_start = 0
    range_end = 44
    default = 30


class ProgressiveLuckQuantity(Range):
    """Number of Progressive Luck items placed in the item pool."""

    display_name = "Progressive Luck Quantity"
    range_start = 0
    range_end = 44
    default = 30


class ProgressiveDeathBagQuantity(Range):
    """Number of Progressive Death Bag items placed in the item pool."""

    display_name = "Progressive Death Bag Quantity"
    range_start = 0
    range_end = 44
    default = 30


class ProgressiveSkillSlotsQuantity(Range):
    """Number of Progressive Skill Slots items placed in the item pool."""

    display_name = "Progressive Skill Slots Quantity"
    range_start = 0
    range_end = 44
    default = 9


class ProgressiveRageGaugeQuantity(Range):
    """Number of Progressive Rage Gauge items placed in the item pool."""

    display_name = "Progressive Rage Gauge Quantity"
    range_start = 0
    range_end = 44
    default = 6


# ---------------------------------------------------------------------------
# Progressive stat gains
# ---------------------------------------------------------------------------













class ProgressiveDeathBagIncrease(Range):
    """Death Bag capacity gained per Progressive Death Bag item."""

    display_name = "Progressive Death Bag Increase"
    range_start = 0
    range_end = 100
    default = 1


class ProgressiveSkillSlotsIncrease(Range):
    """Skill/decal slots gained per Progressive Skill Slots item."""

    display_name = "Progressive Skill Slots Increase"
    range_start = 0
    range_end = 20
    default = 1


class ProgressiveRageGaugeIncrease(Range):
    """Rage Gauge capacity gained per Progressive Rage Gauge item."""

    display_name = "Progressive Rage Gauge Increase"
    range_start = 0
    range_end = 20
    default = 1


class ScreamerCheckChance(Range):
    """Percent chance for an eligible Screamer kill to complete the next
    pending Screamer location in the current 10-floor zone.
    """

    display_name = "Screamer Check Chance"
    range_start = 1
    range_end = 100
    default = 50


class EnableDODArms(DefaultOnToggle):
    """Include D.O.D. Arms weapons and head/body/leg armor in the generated pool."""

    display_name = "Enable D.O.D. Arms"


class EnableWarEnsemble(DefaultOnToggle):
    """Include War Ensemble weapons and head/body/leg armor in the generated pool."""

    display_name = "Enable War Ensemble"


class EnableCandleWolf(DefaultOnToggle):
    """Include Candle Wolf weapons and head/body/leg armor in the generated pool."""

    display_name = "Enable Candle Wolf"


class EnableMILK(DefaultOnToggle):
    """Include M.I.L.K. weapons and head/body/leg armor in the generated pool."""

    display_name = "Enable M.I.L.K."


class GroupArmorSets(Toggle):
    """Replace each complete head/body/legs armor set's three progressive
    families with one progressive. Each receipt grants all member blueprints
    of the next step. A four-step set needs four receipts instead of twelve.
    Isolated pieces and weapons remain separate. Default: enabled.
    """

    display_name = "Group Armor Sets"
    default = 1


class MaximumEquipmentTier(Range):
    """Maximum global equipment tier from the user tier tables (1 to 9).

    Each equipment remains a distinct progressive step. Two equipment types
    in the same tier both keep their own receipt. This is not the number of
    progressive copies per family, nor the item's star rarity.
    """

    display_name = "Maximum Equipment Tier"
    range_start = 1
    range_end = 9
    default = 6


class EquipmentUpgradeSteps(Range):
    """Extra upgrades before each evolution or improvement milestone.

    0 keeps the PDF milestones only. 1 adds +4 before the next star rank;
    2 adds +2 and +4; 4 adds +1,+2,+3,+4. Later milestones use the same
    distribution before +5/+10/+15/+20. A terminal +4 consumes the last
    step: Predator with 2 gives +0,+2,+4. Default: 0.
    """
    display_name = "Equipment Upgrade Steps"
    range_start = 0
    range_end = 4
    default = 0


class Goal(Choice):
    """Final boss, floor51, or a Tengoku arrival goal101..451 in steps of50."""
    display_name = "Goal"
    option_max_sharp = 10
    option_jackson = 20
    option_crowley = 30
    option_taro_gunkanyama = 40
    option_floor_51 = 51
    option_floor_101 = 101
    option_floor_151 = 151
    option_floor_201 = 201
    option_floor_251 = 251
    option_floor_301 = 301
    option_floor_351 = 351
    option_floor_401 = 401
    option_floor_451 = 451
    option_tdm_bronze_i = 10001
    option_tdm_silver_i = 10002
    option_tdm_gold_i = 10003
    option_tdm_platinum_i = 10004
    option_tdm_diamond_i = 10005
    default = 40

    @property
    def tower_floor(self):
        from .TDM import tower_goal
        return tower_goal(self.value)


class TuberChecks(Range):
    """Checks per eligible V-version of this family; one kill advances one check."""
    range_start = 0
    range_end = 1000


class ScratchChecks(TuberChecks):
    display_name = "Scratch Checks Per Version"
    default = 20


class HoveringChecks(TuberChecks):
    display_name = "Hovering Checks Per Version"
    default = 5


class BulletChecks(TuberChecks):
    display_name = "Bullet Checks Per Version"
    default = 10


class BoneChecks(TuberChecks):
    display_name = "Bone Checks Per Version"
    default = 3


class ReversalChecks(TuberChecks):
    display_name = "Reversal Checks Per Version"
    default = 1


class TreasureChecks(TuberChecks):
    display_name = "Treasure Checks Per Version"
    default = 1


class MinimumScreamerChecksPerBand(Range):
    """Minimum number of Screamer check locations in each ten-floor band.
    More checks are added when needed to place all configured items.
    Extra locations are filled with weighted KC fillers. The existing
    Screamer check chance and pity still determine how many kills are needed.
    """
    display_name = "Minimum Screamer Checks Per Ten Floors"
    range_start = 0
    range_end = 2500
    default = 100


class KillCoins2000Percentage(Range):
    """Chance for a filler location to contain 2,000 KC.
    All three KC filler percentages must add up to 100.
    """
    display_name = "2,000 KC Filler Percentage"
    range_start = 0
    range_end = 100
    default = 70


class KillCoins10000Percentage(KillCoins2000Percentage):
    """Chance for a filler location to contain 10,000 KC.
    All three KC filler percentages must add up to 100.
    """
    display_name = "10,000 KC Filler Percentage"
    default = 25


class KillCoins50000Percentage(KillCoins2000Percentage):
    """Chance for a filler location to contain 50,000 KC.
    All three KC filler percentages must add up to 100.
    """
    display_name = "50,000 KC Filler Percentage"
    default = 5


class ScreamerPity(Toggle):
    """Guarantee a Screamer check after ceil(100 / screamer_check_chance)
    eligible kills without a check. Any check resets the counter.
    Counters persist separately for each ten-floor band. Default: enabled.
    """
    display_name = "Screamer Pity"
    default = 1


class ChestChecks(Range):
    """Chest opening checks per ten-floor band, bounded by the goal. Zero disables the color."""
    range_start = 0
    range_end = 1000


class RedChestChecks(ChestChecks):
    display_name = "Red Chest Checks Per Band"
    default = 30


class SilverChestChecks(ChestChecks):
    display_name = "Silver Chest Checks Per Band"
    default = 15


class GoldChestChecks(ChestChecks):
    display_name = "Gold Chest Checks Per Band"
    default = 3


class MaterialChecks(Range):
    """Checks per ordinary material type and star rank. Cloth ranks 1-5 use this count.
    Set to zero to disable these checks. Materials are consumed when picked up.
    """
    display_name = "Material Checks Per Type And Rank"
    range_start = 0
    range_end = 1000
    default = 10


class RareMaterialChecks(Range):
    """Checks per rare material type one star above the selected goal's ordinary ranks.
    Cloth uses material_checks instead. Set to zero to disable rare-rank checks.
    """
    display_name = "Rare Material Checks Per Type"
    range_start = 0
    range_end = 1000
    default = 2


class FactionMetalChecks(Range):
    """Checks per faction metal type and rank available before the selected goal.
    Faction metals reach Purple5 at51, Orange6 at101 and Platinum7 at151+. Zero disables these checks.
    """
    display_name = "Faction Metal Checks Per Type And Rank"
    range_start = 0
    range_end = 1000
    default = 1


class ShopSanity(Toggle):
    """Turn Momoka Kill Coin decals and each tower merchant's materials and
    three fixed blueprint slots into Archipelago purchase locations.
    Requires a matching ShopSanity native runtime.
    """
    display_name = "ShopSanity"
    default = 1


class ProgressiveFloor(Toggle):
    """Require Progressive Floor items for upward escalators within each ten-floor band.
    The 10->11, 20->21, 30->31 and 40->41 transitions are exempt.
    For goals 51F and above, copies beyond 36 allow one carried item each
    through the 41F/51F entry doors. Escalators above 40F are not locked.
    Existing native boss requirements still apply. Disabled by default.
    """
    display_name = "Progressive Floor"
    default = 0


class ProgressiveFloorQuantity(Range):
    """Progressive Floor items in the pool when enabled. Minimums for goals
    10F/20F/30F/40F are 9/18/27/36; goals 51F+ require at least 40.
    Copies beyond 36 increase the 41F/51F entry-door item allowance.
    Received items are not consumed by travel.
    """
    display_name = "Progressive Floor Quantity"
    range_start = 0
    range_end = 1000
    default = 36


class MasteryXPMultiplier(Range):
    """Multiply weapon mastery XP earned from enemy defeats. Normal fighter XP is unchanged."""
    display_name = "Mastery XP Multiplier"
    range_start = 1
    range_end = 100
    default = 1

class MasterySanity(Toggle):
    """Add mastery level checks for weapon families available through this run's AP progressives."""
    display_name = "MasterySanity"

class MasteryChecks(Range):
    """Checks per mastery, evenly spaced through level20, always including level20."""
    display_name = "Checks Per Mastery"
    range_start = 1
    range_end = 20
    default = 20

class MasteryIncludeFists(DefaultOnToggle):
    """Include fist mastery checks when MasterySanity is enabled. Fists also cap at level20."""
    display_name = "Include Fist Mastery"

class TengokuHaterChecks(Range):
    """Number of repeatable Hater checks in floors41-50; for goals floor51 and above."""
    display_name = "41-50 Hater Checks"
    range_start = 0
    range_end = 10000
    default = 100

class TengokuHaterCheckChance(Range):
    """Percent chance per observed Hater death in floors41+ to award a check."""
    display_name = "41+ Hater Check Chance"
    range_start = 1
    range_end = 100
    default = 25

class TengokuHaterPity(Toggle):
    """Guarantee a41+ Hater check (independent streak per band) after ceil(100/chance) kills; reset on success."""
    display_name = "41+ Hater Pity"

class TengokumonHaterChecks(Range):
    """Hater checks in EACH50-floor Tengoku band before the goal. Uses41+Hater chance/pity."""
    display_name='Tengokumon Hater Checks Per Fifty Floors'
    range_start=0
    range_end=1000
    default=100

class TengokumonRedChestChecks(RedChestChecks):
    """Red chest checks in EACH50-floor Tengoku band before the goal."""
    display_name='Tengokumon Red Chest Checks Per Fifty Floors'

class TengokumonSilverChestChecks(SilverChestChecks):
    """Silver chest checks in EACH50-floor Tengoku band before the goal."""
    display_name='Tengokumon Silver Chest Checks Per Fifty Floors'

class TengokumonGoldChestChecks(GoldChestChecks):
    """Gold chest checks in EACH50-floor Tengoku band before the goal."""
    display_name='Tengokumon Gold Chest Checks Per Fifty Floors'

class TDMSanity(Toggle):
    """Include TDM score, rank and per-rank victory checks up to the goal's rank cap.
    TDM goals always enable these checks, even when this option is disabled.
    """
    display_name = "TDMSanity"

class TDMVictoryChecksPerRank(Range):
    """Victory checks for each eligible opponent rank; one successful raid awards one check."""
    display_name = "TDM Victory Checks Per Rank"
    range_start = 0
    range_end = 1000
    default = 5

@dataclass
class LetItDieOptions(PerGameCommonOptions):
    """Player-configurable options in the approved 50WOLF order."""
    starting_fighter_class: StartingFighterClass
    starting_fighter_grade: StartingFighterGrade
    starting_hp: StartingHP
    starting_stm: StartingSTM
    starting_str: StartingSTR
    starting_dex: StartingDEX
    starting_vit: StartingVIT
    starting_luk: StartingLUK
    starting_skill_slots: StartingSkillSlots
    starting_death_bag: StartingDeathBag
    starting_rage_gauge: StartingRageGauge
    progressive_hp_quantity: ProgressiveHPQuantity
    progressive_stm_quantity: ProgressiveSTMQuantity
    progressive_str_quantity: ProgressiveSTRQuantity
    progressive_dex_quantity: ProgressiveDEXQuantity
    progressive_vit_quantity: ProgressiveVITQuantity
    progressive_luck_quantity: ProgressiveLuckQuantity
    progressive_death_bag_quantity: ProgressiveDeathBagQuantity
    progressive_skill_slots_quantity: ProgressiveSkillSlotsQuantity
    progressive_rage_gauge_quantity: ProgressiveRageGaugeQuantity
    progressive_stat_gains: ProgressiveStatGains
    progressive_death_bag_increase: ProgressiveDeathBagIncrease
    progressive_skill_slots_increase: ProgressiveSkillSlotsIncrease
    progressive_rage_gauge_increase: ProgressiveRageGaugeIncrease
    screamer_check_chance: ScreamerCheckChance
    screamer_pity: ScreamerPity
    minimum_screamer_checks_per_band: MinimumScreamerChecksPerBand
    kill_coins_2000_percentage: KillCoins2000Percentage
    kill_coins_10000_percentage: KillCoins10000Percentage
    kill_coins_50000_percentage: KillCoins50000Percentage
    enable_dod_arms: EnableDODArms
    enable_war_ensemble: EnableWarEnsemble
    enable_candle_wolf: EnableCandleWolf
    enable_milk: EnableMILK
    maximum_equipment_tier: MaximumEquipmentTier
    equipment_upgrade_steps: EquipmentUpgradeSteps
    group_armor_sets: GroupArmorSets
    goal: Goal
    tdm_sanity: TDMSanity
    tdm_victory_checks_per_rank: TDMVictoryChecksPerRank
    progressive_floor: ProgressiveFloor
    progressive_floor_quantity: ProgressiveFloorQuantity
    scratch_checks: ScratchChecks
    hovering_checks: HoveringChecks
    bullet_checks: BulletChecks
    bone_checks: BoneChecks
    reversal_checks: ReversalChecks
    treasure_checks: TreasureChecks
    red_chest_checks: RedChestChecks
    silver_chest_checks: SilverChestChecks
    gold_chest_checks: GoldChestChecks
    material_checks: MaterialChecks
    rare_material_checks: RareMaterialChecks
    faction_metal_checks: FactionMetalChecks
    shop_sanity: ShopSanity
    mastery_xp_multiplier: MasteryXPMultiplier
    mastery_sanity: MasterySanity
    mastery_checks: MasteryChecks
    mastery_include_fists: MasteryIncludeFists
    tengoku_hater_checks: TengokuHaterChecks
    tengoku_hater_check_chance: TengokuHaterCheckChance
    tengoku_hater_pity: TengokuHaterPity
    tengokumon_hater_checks: TengokumonHaterChecks
    tengokumon_red_chest_checks: TengokumonRedChestChecks
    tengokumon_silver_chest_checks: TengokumonSilverChestChecks
    tengokumon_gold_chest_checks: TengokumonGoldChestChecks


# The embedded user YAML is the canonical default values and output order.
# Only this world's option subclasses are changed; shared common AP classes stay intact.
from copy import deepcopy as _copy_default
from .YamlTemplate import option_defaults as _yaml_defaults
_reference_defaults = _yaml_defaults()
for _name, _kind in LetItDieOptions.__annotations__.items():
    _kind.default = _copy_default(_kind.from_any(_reference_defaults[_name]).value)
YAML_OPTION_ORDER = tuple(_reference_defaults)
del _name, _kind, _reference_defaults
