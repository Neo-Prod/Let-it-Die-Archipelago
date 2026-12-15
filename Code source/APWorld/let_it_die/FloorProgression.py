"""Optional, non-consumable numbered-floor progression shared with the tracker."""
from dataclasses import dataclass

ITEM_NAME = 'Progressive Floor'
ITEM_ID = 7100010
OPTION_NAMES = frozenset(('progressive_floor', 'progressive_floor_quantity'))
SCHEMA = 2
ENTRY_BASE = 36
ENTRY_TRACKER_REQUIRED = 40


def required_for_floor(floor):
    if type(floor) is not int or not 1 <= floor <= 40:
        raise ValueError('Tower floor must be between 1 and 40')
    return floor - 1 - (floor - 1) // 10


@dataclass(frozen=True)
class FloorPolicy:
    enabled: bool
    quantity: int
    goal: int
    schema: int = 1
    entry_limits: bool = False

    def __post_init__(self):
        if type(self.enabled) is not bool or type(self.quantity) is not int or not 0 <= self.quantity <= 1000:
            raise ValueError('Invalid Progressive Floor configuration')
        if type(self.goal) is not int or self.goal not in (10, 20, 30, 40):
            raise ValueError('Invalid Progressive Floor goal')
        if (type(self.schema) is not int or self.schema not in (1, 2)
                or type(self.entry_limits) is not bool
                or (self.entry_limits and (self.schema != 2 or not self.enabled or self.goal != 40))):
            raise ValueError('Invalid Floor entry-limit policy')
        minimum = ENTRY_TRACKER_REQUIRED if self.entry_limits else required_for_floor(self.goal)
        if self.enabled and self.quantity < minimum:
            raise ValueError(f'LET IT DIE requires at least {minimum} Progressive Floor items for this goal; YAML provides {self.quantity}.')

    @property
    def pool_count(self):
        return self.quantity if self.enabled else 0

    def can_enter(self, state, player, floor):
        if type(floor)is int and 41<=floor<=451:return True
        return not self.enabled or state.has(ITEM_NAME, player, required_for_floor(floor))

    def slot_data(self):
        value = dict(schema=self.schema, enabled=self.enabled, quantity=self.quantity, goal=self.goal)
        if self.schema >= 2:
            value['entry_limits'] = self.entry_limits
        return value

    def entry_ready(self, state, player):
        """Tracker assumes one weapon and three armor pieces, not an escalator lock."""
        return not self.entry_limits or state.has(ITEM_NAME, player, ENTRY_TRACKER_REQUIRED)


def from_options(options, schema=SCHEMA):
    from .Hazama import core_goal
    goal = int(options.goal.tower_floor)
    enabled = bool(options.progressive_floor.value)
    return FloorPolicy(enabled, int(options.progressive_floor_quantity.value), core_goal(goal),
                       schema or 1, bool(schema >= 2 and enabled and goal >= 51))


def from_slot_data(slot_data):
    value = slot_data.get('floor_progression')
    if value is None:
        from .Hazama import core_goal
        return FloorPolicy(False, 0, core_goal(int(slot_data.get('goal', 40))))
    if type(value) is not dict or type(value.get('schema')) is not int or value['schema'] not in (1, 2):
        raise ValueError('Unsupported Floor progression slot policy')
    schema = value['schema']
    if set(value) != {'schema', 'enabled', 'quantity', 'goal'} | ({'entry_limits'} if schema == 2 else set()):
        raise ValueError('Unsupported Floor progression slot fields')
    policy = FloorPolicy(value['enabled'], value['quantity'], value['goal'], schema, value.get('entry_limits', False))
    from .Hazama import core_goal
    if policy.goal != core_goal(slot_data.get('goal')):
        raise ValueError('Floor progression goal mismatch')
    if schema == 2 and policy.entry_limits != (policy.enabled and slot_data['goal'] >= 51):
        raise ValueError('Floor entry-limit goal mismatch')
    return policy
