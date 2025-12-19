'''
Example of applying complex rules against a single MO
'''
import copy
import logging

from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import (Action, Fact, Rule,
                                                        RuleGroup)
from common.customers.tefuk.design.rules.engine.conditions import (
    fdd_and_tdd_in_single_logical_node, fdd_and_tdd_not_in_single_logical_node,
    is_flexi, l2300_in_lnbts, l2300_not_in_lnbts,
    lnbts_actInterEnbDLCAggr_disabled, lnbts_actInterEnbDLCAggr_enabled)

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'CAGENB'

################################################################################
# RULE 1
################################################################################
RULE_1A = [Action({
    'pcellUlPathlossThresh': '',
    'pcellUlPathlossOffset': ''
})]
RULE_1B = [Action({
    'pcellUlPathlossThresh': 110,
    'pcellUlPathlossOffset': 5
})]
RULE_1C = [Action({
    'pcellUlPathlossThresh': '',
    'pcellUlPathlossOffset': ''
})]

RULES_1 = [
    Rule(f'{CLASS_ABBR}.Rule_1A', [
        fdd_and_tdd_not_in_single_logical_node,
        l2300_not_in_lnbts
    ], RULE_1A),

    Rule(f'{CLASS_ABBR}.Rule_1B', [
        fdd_and_tdd_not_in_single_logical_node,
        l2300_in_lnbts
    ], RULE_1B),

    Rule(f'{CLASS_ABBR}.Rule_1C', [
         fdd_and_tdd_in_single_logical_node
         ], RULE_1C)
]

RULE_1 = RuleGroup(f'{CLASS_ABBR}.Rule_1', RULES_1)

################################################################################
################################################################################

RULES = [RULE_1]

################################################################################
################################################################################


class RuleSetCAGENB(RuleSet):

    @property
    def rules(self):
        ########################################################################
        # RULE 1 Flexi (Legacy)
        ########################################################################
        RULE_1A_LGCY = [Action({})]
        RULE_1B_LGCY = [Action({
            'caClusterEnbList': {
                'lnBtsId': self.data.co_loc_site_id,
                'numSrioLinks': '1'
            }
        })]

        RULES_1_LGCY = [
            Rule('CAGENB.Rule_1A_LGCY', [
                 lnbts_actInterEnbDLCAggr_disabled,
                 is_flexi
                 ], RULE_1A_LGCY),

            Rule('CAGENB.Rule_1B_LGCY', [
                 lnbts_actInterEnbDLCAggr_enabled,
                 is_flexi
                 ], RULE_1B_LGCY)
        ]

        RULE_1_LGCY = RuleGroup(f'{CLASS_ABBR}.Rule_1_LGCY', RULES_1_LGCY)

        RULES = [RULE_1_LGCY]

        return RULES

    def apply(self):
        fact = Fact(self.data)
        rules = self.rules
        rules.extend(copy.deepcopy(RULES))
        self.single_instance(rules, fact, '0')
