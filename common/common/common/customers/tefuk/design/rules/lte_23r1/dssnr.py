import copy
import logging

from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import (Action, Fact, Rule,
                                                        RuleGroup)
from common.customers.tefuk.design.rules.engine.conditions import (is_dss_cell,
                                                                   is_sector_1,
                                                                   is_sector_2,
                                                                   is_sector_3)

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'DSSNR'

################################################################################
# RULE 1 Airscale
################################################################################
RULE_1A = [Action({'dssNrCellId': 7})]
RULE_1B = [Action({'dssNrCellId': 8})]
RULE_1C = [Action({'dssNrCellId': 9})]

RULES_1 = [
    Rule(f'{CLASS_ABBR}.Rule_1A', [is_sector_1], RULE_1A),
    Rule(f'{CLASS_ABBR}.Rule_1B', [is_sector_2], RULE_1B),
    Rule(f'{CLASS_ABBR}.Rule_1C', [is_sector_3], RULE_1C)
]

RULE_1 = RuleGroup(f'{CLASS_ABBR}.Rule_1', RULES_1)

RULES = [RULE_1]


class RuleSetDSSNR(RuleSet):

    def apply(self):
        fact = Fact(self.data)

        if is_dss_cell.evaluate(fact):
            rules = copy.deepcopy(RULES)
            self.single_instance(rules, fact, 0)
