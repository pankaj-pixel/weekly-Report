import copy
import logging

from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import (Action, Fact, Rule,
                                                        RuleGroup)
from common.customers.tefuk.design.rules.engine.conditions import (
    any_cell_has_5g_anchor, fdd_and_tdd_in_single_logical_node,
    fdd_and_tdd_not_in_single_logical_node, is_airscale, is_flexi,
    no_cell_has_5g_anchor, only_fdd_in_lnbts, only_tdd_in_lnbts)
from common.customers.tefuk.design.rules.lte_23r1.lnbts import RULES_18

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'ANR'

################################################################################
# RULE 1 Airscale
################################################################################
RULE_1A = [Action({'actAutoNrNeighRemoval': 0})]
RULE_1B = [Action({'actAutoNrNeighRemoval': 1})]
RULE_1C = [Action({'actAutoNrNeighRemoval': 0})]
RULE_1D = [Action({'actAutoNrNeighRemoval': 1})]

RULES_1 = [
    Rule(f'{CLASS_ABBR}.Rule_1A', [no_cell_has_5g_anchor], RULE_1A),
    Rule(f'{CLASS_ABBR}.Rule_1B', [
        any_cell_has_5g_anchor,
        fdd_and_tdd_not_in_single_logical_node,
        only_fdd_in_lnbts
    ], RULE_1B),
    Rule(f'{CLASS_ABBR}.Rule_1C', [
        any_cell_has_5g_anchor,
        fdd_and_tdd_not_in_single_logical_node,
        only_tdd_in_lnbts
    ], RULE_1C),
    Rule(f'{CLASS_ABBR}.Rule_1D', [
         fdd_and_tdd_in_single_logical_node
         ], RULE_1D)
]

RULE_1 = RuleGroup(f'{CLASS_ABBR}.Rule_1', RULES_1)

################################################################################
# RULE 1 Flexi
################################################################################
RULE_1A_LGCY = [Action({'actAutoNrNeighRemoval': 0})]
RULE_1B_LGCY = [Action({'actAutoNrNeighRemoval': 1})]

RULES_1_LGCY = [
    Rule(f'{CLASS_ABBR}.Rule_1A_LGCY', [
        is_flexi,
        *RULES_18[0].conditions,
        *RULES_18[2].conditions
    ], RULE_1A_LGCY),

    Rule(f'{CLASS_ABBR}.Rule_1B_LGCY', [
        is_flexi,
        *RULES_18[1].conditions,
        *RULES_18[3].conditions
    ], RULE_1B_LGCY)
]

RULE_1_LGCY = RuleGroup(f'{CLASS_ABBR}.Rule_1_LGCY', RULES_1_LGCY)

################################################################################
################################################################################

RULES_AIRSCALE = [RULE_1]
RULES_FLEXI = [RULE_1_LGCY]

################################################################################
################################################################################


class RuleSetANR(RuleSet):

    def apply(self):
        fact = Fact(self.data)

        if is_airscale.evaluate(fact):
            rules = copy.deepcopy(RULES_AIRSCALE)
            self.single_instance(rules, fact, 0)
        elif is_flexi.evaluate(fact):
            rules = copy.deepcopy(RULES_FLEXI)
            self.single_instance(rules, fact, 0)
