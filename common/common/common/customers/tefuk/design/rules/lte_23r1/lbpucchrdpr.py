import copy
import logging

from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import (Action, Fact, Rule,
                                                        RuleGroup)
from common.customers.tefuk.design.rules.engine.conditions import (
    is_l2300, is_not_l2300)

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'LBPUCCHRDPR'

################################################################################
# RULE 1
################################################################################
RULE_1A = [Action({'minNumUeIncrPucchExp': ''})]
RULE_1B = [Action({'minNumUeIncrPucchExp': 144})]

RULES_1 = [
    Rule(f'{CLASS_ABBR}.Rule_1A', [is_not_l2300], RULE_1A),
    Rule(f'{CLASS_ABBR}.Rule_1B', [is_l2300], RULE_1B)
]

RULE_1 = RuleGroup(f'{CLASS_ABBR}.Rule_1', RULES_1)

################################################################################
################################################################################

RULES = [RULE_1]

################################################################################
################################################################################


class RuleSetLBPUCCHRDPR(RuleSet):

    def apply(self):
        fact = Fact(self.data)
        rules = copy.deepcopy(RULES)
        self.single_instance(rules, fact, 0)
