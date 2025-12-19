
import copy
import logging

from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import (Action, Fact, Rule,
                                                        RuleGroup)
from common.customers.tefuk.design.rules.engine.conditions import (
    any_cell_has_5g_anchor, no_cell_has_5g_anchor, vf_nbiot_in_lnbts,
    vf_nbiot_not_in_lnbts)

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'PMRNL'

################################################################################
# RULE 1
################################################################################
RULE_1A = [Action({
    'mtX2gNB': 0,
    'mtX2gNBperCell': 0
})]
RULE_1B = [Action({
    'mtX2gNB': 60,
    'mtX2gNBperCell': 60
})]

RULES_1 = [
    Rule(f'{CLASS_ABBR}.Rule_1A', [no_cell_has_5g_anchor], RULE_1A),
    Rule(f'{CLASS_ABBR}.Rule_1B', [any_cell_has_5g_anchor], RULE_1B)
]

RULE_1 = RuleGroup(f'{CLASS_ABBR}.Rule_1', RULES_1)

################################################################################
# RULE 2
################################################################################
RULE_2A = [Action({
    'mtNBIoT': 0,
    'mtNbIotAccessibility': 0,
    'mtNBIoTBtsLevel': 0,
    'mtNBIoTBtsSpare': 0,
    'mtNbIotRetainability': 0,
    'mtNbIotUsage': 0,
    'mtNbIotPowerQuality': 0
})]
RULE_2B = [Action({
    'mtNBIoT': 3,
    'mtNbIotAccessibility': 3,
    'mtNBIoTBtsLevel': 60,
    'mtNBIoTBtsSpare': 3,
    'mtNbIotRetainability': 3,
    'mtNbIotUsage': 3,
    'mtNbIotPowerQuality': 3
})]

RULES_2 = [
    Rule(f'{CLASS_ABBR}.Rule_2A', [vf_nbiot_not_in_lnbts], RULE_2A),
    Rule(f'{CLASS_ABBR}.Rule_2B', [vf_nbiot_in_lnbts], RULE_2B)
]

RULE_2 = RuleGroup(f'{CLASS_ABBR}.Rule_2', RULES_2)

################################################################################
################################################################################

RULES = [RULE_1, RULE_2]

################################################################################
################################################################################


class RuleSetPMRNL(RuleSet):

    def apply(self):
        fact = Fact(self.data)
        rules = copy.deepcopy(RULES)
        self.single_instance(rules, fact, '0')
