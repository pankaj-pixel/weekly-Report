import copy
import logging

from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import (Action, Fact, Rule,
                                                        RuleGroup)
from common.customers.tefuk.design.rules.engine.conditions import (
    co_sited_tef_l900, is_not_nbiot, is_tefuk, no_co_sited_tef_l900)

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'GNFL'


################################################################################
# INSTANCE RULES
################################################################################
RULE_1A = [Action({'gerArfcnVal': [x for x in range(101, 125)]})]
RULE_1B = [Action({'gerArfcnVal': [x for x in range(113, 125)]})]


RULES_1 = [
    Rule(f'{CLASS_ABBR}.Rule_1A', [is_tefuk, no_co_sited_tef_l900], RULE_1A),
    Rule(f'{CLASS_ABBR}.Rule_1B', [is_tefuk, co_sited_tef_l900], RULE_1B)
]


RULE_1 = RuleGroup(f'{CLASS_ABBR}.Rule_1', RULES_1)

################################################################################
################################################################################

RULES = [RULE_1]

################################################################################
################################################################################


class RuleSetGNFL(RuleSet):

    def apply(self):
        fact = Fact(self.data)

        if is_not_nbiot.evaluate(fact):
            rules = copy.deepcopy(RULES)
            self.single_instance(rules, fact, 1)
