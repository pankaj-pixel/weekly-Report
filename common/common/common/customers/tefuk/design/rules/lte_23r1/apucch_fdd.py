'''
Example of applying simple rules against a single MO
'''
import copy
import logging

from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import (Action, Fact, Rule,
                                                        RuleGroup)
from common.customers.tefuk.design.rules.engine.conditions import (
    is_fdd, is_l800, is_not_l800, is_sector_123, is_sector_456, is_sector_789,
    is_tefuk, is_vfuk)

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'APUCCH_FDD'

################################################################################
# RULE 1
################################################################################
RULE_1A = [Action({'selectPrachRegion': 4})]
RULE_1B = [Action({'selectPrachRegion': 3})]
RULE_1C = [Action({'selectPrachRegion': 3})]
RULE_1D = [Action({'selectPrachRegion': 4})]
RULE_1E = [Action({'selectPrachRegion': 3})]

RULES_1 = [
    Rule(f'{CLASS_ABBR}.Rule_1A', [is_sector_123, is_tefuk, is_l800], RULE_1A),
    Rule(f'{CLASS_ABBR}.Rule_1B', [
         is_sector_123, is_tefuk, is_not_l800], RULE_1B),
    Rule(f'{CLASS_ABBR}.Rule_1C', [is_sector_123, is_vfuk], RULE_1C),
    Rule(f'{CLASS_ABBR}.Rule_1D', [is_sector_456], RULE_1D),
    Rule(f'{CLASS_ABBR}.Rule_1E', [is_sector_789], RULE_1E)
]

RULE_1 = RuleGroup(f'{CLASS_ABBR}.Rule_1', RULES_1)

################################################################################
################################################################################

RULES = [RULE_1]

################################################################################
################################################################################


class RuleSetAPUCCH_FDD(RuleSet):

    def apply(self):
        fact = Fact(self.data)

        if is_fdd.evaluate(fact):
            rules = copy.deepcopy(RULES)
            self.single_instance(rules, fact, 0)
