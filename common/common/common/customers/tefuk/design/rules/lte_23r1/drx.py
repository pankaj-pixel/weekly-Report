import copy
import logging

from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import (Action, Fact, Rule,
                                                        RuleGroup)
from common.customers.tefuk.design.rules.engine.conditions import (
    is_dss_cell, is_not_dss_cell)

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'DRX'

################################################################################
# RULE 1
################################################################################
RULE_1A = [Action({
    'drxProfile2drxInactivityT': 10,
    'drxProfile2drxOnDuratT': 10,
    'drxProfile2drxRetransT': 16,
    'drxProfile3drxOnDuratT': 10,
    'drxProfile3drxRetransT': 16
})]
RULE_1B = [Action({
    'drxProfile2drxInactivityT': 4,
    'drxProfile2drxOnDuratT': 4,
    'drxProfile2drxRetransT': 4,
    'drxProfile3drxOnDuratT': 6,
    'drxProfile3drxRetransT': 4
})]

RULES_1 = [
    Rule(f'{CLASS_ABBR}.Rule_1A', [is_dss_cell], RULE_1A),
    Rule(f'{CLASS_ABBR}.Rule_1B', [is_not_dss_cell], RULE_1B)
]

RULE_1 = RuleGroup(f'{CLASS_ABBR}.Rule_1', RULES_1)

RULES = [RULE_1]


class RuleSetDRX(RuleSet):

    def apply(self):
        fact = Fact(self.data)
        rules = copy.deepcopy(RULES)
        self.single_instance(rules, fact, 0)
