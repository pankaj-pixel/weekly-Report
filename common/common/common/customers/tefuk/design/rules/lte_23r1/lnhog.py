
import copy
import logging

from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import (Action, Fact, Rule,
                                                        RuleGroup)
from common.customers.tefuk.design.rules.engine.conditions import (
    co_sited_tef_l900, is_l700, is_l800, is_l900, is_l1800, is_l2100,
    is_l2100_10mhz, is_l2300, is_l2600, is_rc3, is_tefuk, is_true, is_vfuk,
    no_co_sited_tef_l900)

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'LNHOG'

################################################################################
# RULE 1
################################################################################
RULE_1A_1AA = [Action({
    'b2Threshold1RsrqGERAN': '',
    'b2Threshold1RsrqGERANQci1': '',
    'b2TimeToTriggerRsrqGERANMeas': '',
    'hysB2ThresholdRsrqGERAN': '',
    'reportIntervalRsrqGERAN': ''
})]
RULE_1B = [Action({
    'b2Threshold1RsrqGERAN': -200,
    'b2Threshold1RsrqGERANQci1': -185,
    'b2TimeToTriggerRsrqGERANMeas': 11,
    'hysB2ThresholdRsrqGERAN': 0,
    'reportIntervalRsrqGERAN': 3
})]
RULE_1C = [Action({
    'b2Threshold1RsrqGERAN': -200,
    'b2Threshold1RsrqGERANQci1': -185,
    'b2TimeToTriggerRsrqGERANMeas': 11,
    'hysB2ThresholdRsrqGERAN': 0,
    'reportIntervalRsrqGERAN': 3
})]

RULES_1 = [
    Rule(f'{CLASS_ABBR}.Rule_1B', [is_vfuk, is_l800, is_rc3], RULE_1B),
    Rule(f'{CLASS_ABBR}.Rule_1C', [is_vfuk, is_l2100], RULE_1C),
    Rule(f'{CLASS_ABBR}.Rule_1A', [is_vfuk, is_true], RULE_1A_1AA)
]

RULE_1 = RuleGroup(f'{CLASS_ABBR}.Rule_1', RULES_1)

################################################################################
# RULE 2
################################################################################
RULE_2A = [Action({'b2Threshold2RssiGERANQci1': 20})]
RULE_2B = [Action({'b2Threshold2RssiGERANQci1': 40})]

RULES_2 = [
    Rule(f'{CLASS_ABBR}.Rule_2A', [is_vfuk, is_l800], RULE_2A),
    Rule(f'{CLASS_ABBR}.Rule_2A', [is_vfuk, is_l900], RULE_2A),
    Rule(f'{CLASS_ABBR}.Rule_2B', [is_vfuk, is_l1800], RULE_2B),
    Rule(f'{CLASS_ABBR}.Rule_2B', [is_vfuk, is_l2100], RULE_2B),
    Rule(f'{CLASS_ABBR}.Rule_2B', [is_vfuk, is_l2600], RULE_2B)
]

RULE_2 = RuleGroup(f'{CLASS_ABBR}.Rule_2', RULES_2)

################################################################################
# RULE 3
################################################################################
RULE_3A = [Action({
    'b2Threshold1RsrqGERAN': '',
    'b2Threshold1RsrqGERANQci1': '',
    'b2TimeToTriggerRsrqGERANMeas': '',
    'hysB2ThresholdRsrqGERAN': '',
    'reportIntervalRsrqGERAN': ''
})]
RULE_3B = [Action({
    'b2Threshold1RsrqGERAN': -190,
    'b2Threshold1RsrqGERANQci1': -190,
    'b2TimeToTriggerRsrqGERANMeas': 13,
    'hysB2ThresholdRsrqGERAN': 0,
    'reportIntervalRsrqGERAN': 3
})]

RULES_3 = [
    Rule(f'{CLASS_ABBR}.Rule_3A', [is_tefuk, is_l800], RULE_3A),
    Rule(f'{CLASS_ABBR}.Rule_3A', [is_tefuk, is_l700], RULE_3A),
    Rule(f'{CLASS_ABBR}.Rule_3A', [is_tefuk, is_l900], RULE_3A),
    Rule(f'{CLASS_ABBR}.Rule_3A', [is_tefuk, is_l1800], RULE_3A),
    Rule(f'{CLASS_ABBR}.Rule_3A', [is_tefuk, is_l2300], RULE_3A),
    Rule(f'{CLASS_ABBR}.Rule_3B', [is_tefuk, is_l2100_10mhz], RULE_3B)
]

RULE_3 = RuleGroup(f'{CLASS_ABBR}.Rule_3', RULES_3)

################################################################################
# RULE 4
################################################################################
RULE_4A = [Action({'arfcnValueListGERAN': [x for x in range(101, 125)]})]
RULE_4B = [Action({'arfcnValueListGERAN': [x for x in range(113, 125)]})]

RULES_4 = [
    Rule(f'{CLASS_ABBR}.Rule_4A', [is_tefuk, no_co_sited_tef_l900], RULE_4A),
    Rule(f'{CLASS_ABBR}.Rule_4B', [is_tefuk, co_sited_tef_l900], RULE_4B)
]

RULE_4 = RuleGroup(f'{CLASS_ABBR}.Rule_4', RULES_4)

################################################################################
################################################################################

RULES = [RULE_1, RULE_2, RULE_3, RULE_4]

################################################################################
################################################################################


class RuleSetLNHOG(RuleSet):

    def apply(self):
        fact = Fact(self.data)
        rules = copy.deepcopy(RULES)
        self.single_instance(rules, fact, 0)
