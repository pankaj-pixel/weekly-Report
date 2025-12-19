
import copy
import logging

from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import (Action, Fact, Rule,
                                                        RuleGroup)
from common.customers.tefuk.design.rules.engine.conditions import (
    co_sited_nr3400_40mhz, co_sited_nr3400_50mhz, co_sited_vf_nr5g,
    vf_cells_in_lnbts)

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'ENDCMEASCONF'

################################################################################
# RULE 1
################################################################################
RULE_1A = [Action({
    'carrierFreqNrCell': 629280,
    'ssbDuration': 0
})]
RULE_1B = [Action({
    'carrierFreqNrCell': 628992,
    'ssbDuration': 1
})]

RULES_1 = [
    Rule(f'{CLASS_ABBR}.Rule_1A', [co_sited_nr3400_40mhz], RULE_1A),
    Rule(f'{CLASS_ABBR}.Rule_1B', [co_sited_nr3400_50mhz], RULE_1B)
]

RULE_1 = RuleGroup(f'{CLASS_ABBR}.Rule_1', RULES_1)

################################################################################
################################################################################

RULES = [RULE_1]

################################################################################
################################################################################


class RuleSetENDCMEASCONF(RuleSet):

    def apply(self):
        fact = Fact(self.data)

        if co_sited_vf_nr5g.evaluate(fact) and vf_cells_in_lnbts.evaluate(fact):
            rules = copy.deepcopy(RULES)
            self.single_instance(rules, fact, '0')
