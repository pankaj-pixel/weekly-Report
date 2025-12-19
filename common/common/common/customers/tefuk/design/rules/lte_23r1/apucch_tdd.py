import copy
import logging

from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import (Action, Fact, Rule,
                                                        RuleGroup)
from common.customers.tefuk.design.rules.engine.conditions import (
    is_not_sector_369, is_sector_369, is_tdd)

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'APUCCH_TDD'

################################################################################
# RULE 1
################################################################################
RULE_1A = [Action({'selectPrachRegion': 6})]
RULE_1B = [Action({'selectPrachRegion': 5})]

RULES_1 = [
    Rule(f'{CLASS_ABBR}.Rule_1A', [is_not_sector_369], RULE_1A),
    Rule(f'{CLASS_ABBR}.Rule_1B', [is_sector_369], RULE_1B)
]

RULE_1 = RuleGroup(f'{CLASS_ABBR}.Rule_1', RULES_1)

################################################################################
################################################################################

RULES = [RULE_1]

################################################################################
################################################################################


class RuleSetAPUCCH_TDD(RuleSet):

    def apply(self):
        fact = Fact(self.data)

        if is_tdd.evaluate(fact):
            rules = copy.deepcopy(RULES)
            self.single_instance(rules, fact, 0)
