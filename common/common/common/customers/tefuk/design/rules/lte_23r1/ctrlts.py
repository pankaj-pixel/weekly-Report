import copy
import logging

import common.customers.tefuk.constants as constants
from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import (Action, Fact, Rule,
                                                        RuleGroup)
from common.customers.tefuk.design.rules.engine.conditions import (is_rc1,
                                                                   is_rc2,
                                                                   is_rc3,
                                                                   is_rc4)

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'ANR'

################################################################################
# RULE 1
################################################################################
RULE_1A = [Action({'netActIpAddr': constants.EMS_IP_NOK1})]
RULE_1B = [Action({'netActIpAddr': constants.EMS_IP_NOK2})]
RULE_1C = [Action({'netActIpAddr': constants.EMS_IP_NOK3})]
RULE_1D = [Action({'netActIpAddr': constants.EMS_IP_NOK4})]

RULES_1 = [
    Rule(f'{CLASS_ABBR}.Rule_1A', [is_rc1], RULE_1A),
    Rule(f'{CLASS_ABBR}.Rule_1B', [is_rc2], RULE_1B),
    Rule(f'{CLASS_ABBR}.Rule_1C', [is_rc3], RULE_1C),
    Rule(f'{CLASS_ABBR}.Rule_1D', [is_rc4], RULE_1D)
]

RULE_1 = RuleGroup(f'{CLASS_ABBR}.Rule_1', RULES_1)

################################################################################
################################################################################

RULES = [RULE_1]

################################################################################
################################################################################


class RuleSetCTRLTS(RuleSet):
    def apply(self):
        fact = Fact(self.data)
        rules = copy.deepcopy(RULES)
        self.single_instance(rules, fact, 1)
