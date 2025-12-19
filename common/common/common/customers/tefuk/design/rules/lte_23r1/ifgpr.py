import copy
import logging

from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import (Action, Fact, Rule,
                                                        RuleGroup)
from common.customers.tefuk.design.rules.engine.conditions import (
    co_sited_tef_l900, is_tefuk)

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'IFGPR'

################################################################################
# RULE 1 Airscale
################################################################################
RULE_1A = [Action({
    'algSelection': 3,
    'groupPrio': 1,
    'groupSize': 2
})]

RULES_1 = [
    Rule(f'{CLASS_ABBR}.Rule_1A', [is_tefuk, co_sited_tef_l900], RULE_1A)
]

RULE_1 = RuleGroup(f'{CLASS_ABBR}.Rule_1', RULES_1)

################################################################################
################################################################################

RULES = [RULE_1]

################################################################################
################################################################################


class RuleSetIFGPR(RuleSet):
    # TODO: test with databuild that has L900

    def apply(self):
        fact = Fact(self.data)

        if co_sited_tef_l900.evaluate(fact):
            rules = copy.deepcopy(RULES)
            self.single_instance([], fact, 1)
