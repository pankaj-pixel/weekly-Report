import copy
import logging

from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import (Action, Condition,
                                                        Fact, Rule, RuleGroup)
from common.customers.tefuk.design.rules.engine.conditions import (
    is_dss_cell, is_not_dss_cell)

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'SDRX'


def create_instance_rule(fact, *args):
    return True


RULE_1A = [Action({
    'drxSmartProfile2drxInactivityT': 10,
    'drxSmartProfile2drxOnDuratT': 10,
    'drxSmartProfile2drxRetransT': 16,
    'drxSmartProfile3drxOnDuratT': 10,
    'drxSmartProfile3drxRetransT': 16
})]
RULE_1B = [Action({
    'drxSmartProfile2drxInactivityT': 4,
    'drxSmartProfile2drxOnDuratT': 4,
    'drxSmartProfile2drxRetransT': 4,
    'drxSmartProfile3drxOnDuratT': 6,
    'drxSmartProfile3drxRetransT': 4
})]

RULES_X = [
    Rule(f'{CLASS_ABBR}.Rule_1A', [is_dss_cell], RULE_1A),
    Rule(f'{CLASS_ABBR}.Rule_1B', [is_not_dss_cell], RULE_1B)
]

RULE_X = RuleGroup(f'{CLASS_ABBR}.Rule', RULES_X)

################################################################################
################################################################################

RULES = [RULE_X]

################################################################################
################################################################################


class RuleSetSDRX(RuleSet):

    def apply(self):
        fact = Fact(self.data)
        rules = copy.deepcopy(RULES)
        self.single_instance(rules, fact, '0')
