import copy
import logging

from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import (Action, Fact, Rule,
                                                        RuleGroup)
from common.customers.tefuk.design.rules.engine.conditions import (
    any_fdd_cells_in_node, more_than_one_l2300_band_in_node,
    no_more_than_one_non_l2300_band_in_node)

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)


CLASS_ABBR = 'LNBTS_FDD'

################################################################################
# RULE 1
################################################################################
RULE_1A = [Action({'actDualBand': 0})]
RULE_1B = [Action({'actDualBand': 1})]

RULES_1 = [
    Rule(f'{CLASS_ABBR}.Rule_1A', [
         no_more_than_one_non_l2300_band_in_node], RULE_1A),
    Rule(f'{CLASS_ABBR}.Rule_1B', [
         more_than_one_l2300_band_in_node], RULE_1B)
]

RULE_1 = RuleGroup(f'{CLASS_ABBR}.Rule_1', RULES_1)

################################################################################
################################################################################

RULES = [RULE_1]

################################################################################
################################################################################


class RuleSetLNBTS_FDD(RuleSet):

    def apply(self):
        fact = Fact(self.data)

        if any_fdd_cells_in_node.evaluate(fact):
            rules = copy.deepcopy(RULES)
            self.single_instance(rules, fact, 0)
