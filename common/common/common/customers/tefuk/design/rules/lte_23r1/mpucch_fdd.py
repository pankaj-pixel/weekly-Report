import copy
import logging

from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import (Action, Fact, Rule,
                                                        RuleGroup)
from common.customers.tefuk.design.rules.engine.conditions import (
    is_airscale, is_fdd, is_flexi, is_mimo_disabled, is_mimo_enabled, is_tefuk,
    is_vfuk, lnbts_actInterEnbDLCAggr_disabled,
    lnbts_actInterEnbDLCAggr_enabled, more_than_one_tef_carrier_in_csr,
    more_than_one_tef_carrier_in_lnbts, more_than_one_vf_carrier_in_csr,
    more_than_one_vf_carrier_in_lnbts, more_than_two_tef_carriers_in_csr,
    more_than_two_tef_carriers_in_lnbts, more_than_two_vf_carriers_in_csr,
    more_than_two_vf_carriers_in_lnbts, no_more_than_two_tef_carriers_in_csr,
    no_more_than_two_tef_carriers_in_lnbts,
    no_more_than_two_vf_carriers_in_csr, no_more_than_two_vf_carriers_in_lnbts,
    one_tef_carrier_in_csr, one_tef_carrier_in_lnbts, one_vf_carrier_in_csr,
    one_vf_carrier_in_lnbts)

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'MPUCCH_FDD'

################################################################################
# RULE 1
################################################################################
RULE_1A = [Action({'riEnable': 1})]
RULE_1B = [Action({'riEnable': 0})]
RULE_1C = [Action({'riEnable': 1})]
RULE_1D = [Action({'riEnable': 0})]

RULES_1 = [
    Rule(f'{CLASS_ABBR}.Rule_1A', [is_tefuk, is_mimo_enabled], RULE_1A),
    Rule(f'{CLASS_ABBR}.Rule_1B', [is_tefuk, is_mimo_disabled], RULE_1B),
    Rule(f'{CLASS_ABBR}.Rule_1C', [is_vfuk, is_mimo_enabled], RULE_1C),
    Rule(f'{CLASS_ABBR}.Rule_1D', [is_vfuk, is_mimo_disabled], RULE_1D)
]

RULE_1 = RuleGroup(f'{CLASS_ABBR}.Rule_1', RULES_1)

################################################################################
# RULE 2
################################################################################
RULE_2A = [Action({
    'nPucchF3Prbs': 0,
    'nCqiRb': 4
})]
RULE_2B = [Action({
    'nPucchF3Prbs': 1,
    'nCqiRb': 5
})]
RULE_2C = [Action({
    'nPucchF3Prbs': 0,
    'nCqiRb': 4
})]
RULE_2D = [Action({
    'nPucchF3Prbs': 1,
    'nCqiRb': 5
})]
RULE_2E = [Action({
    'nPucchF3Prbs': 0,
    'nCqiRb': 4
})]
RULE_2F = [Action({
    'nPucchF3Prbs': 1,
    'nCqiRb': 5
})]
RULE_2G = [Action({
    'nPucchF3Prbs': 0,
    'nCqiRb': 4
})]
RULE_2H = [Action({
    'nPucchF3Prbs': 1,
    'nCqiRb': 5
})]

RULES_2 = [
    Rule(f'{CLASS_ABBR}.Rule_2A', [
        is_tefuk,
        no_more_than_two_tef_carriers_in_lnbts,
        is_airscale
    ], RULE_2A),
    Rule(f'{CLASS_ABBR}.Rule_2B', [
        is_tefuk,
        more_than_two_tef_carriers_in_lnbts,
        is_airscale
    ], RULE_2B),
    Rule(f'{CLASS_ABBR}.Rule_2E', [
        is_vfuk,
        no_more_than_two_vf_carriers_in_lnbts,
        is_airscale
    ], RULE_2E),
    Rule(f'{CLASS_ABBR}.Rule_2F', [
        is_vfuk,
        more_than_two_vf_carriers_in_lnbts,
        is_airscale
    ], RULE_2F),

    Rule(f'{CLASS_ABBR}.Rule_2A_LGCY', [
        is_tefuk,
        lnbts_actInterEnbDLCAggr_disabled,
        no_more_than_two_tef_carriers_in_lnbts,
        is_flexi
    ], RULE_2A),
    Rule(f'{CLASS_ABBR}.Rule_2B_LGCY', [
        is_tefuk,
        lnbts_actInterEnbDLCAggr_disabled,
        more_than_two_tef_carriers_in_lnbts,
        is_flexi
    ], RULE_2B),
    Rule(f'{CLASS_ABBR}.Rule_2C_LGCY', [
        is_tefuk,
        lnbts_actInterEnbDLCAggr_enabled,
        no_more_than_two_tef_carriers_in_csr,
        is_flexi
    ], RULE_2C),
    Rule(f'{CLASS_ABBR}.Rule_2D_LGCY', [
        is_tefuk,
        lnbts_actInterEnbDLCAggr_enabled,
        more_than_two_tef_carriers_in_csr,
        is_flexi
    ], RULE_2D),

    Rule(f'{CLASS_ABBR}.Rule_2E_LGCY', [
        is_vfuk,
        lnbts_actInterEnbDLCAggr_disabled,
        no_more_than_two_vf_carriers_in_lnbts,
        is_flexi
    ], RULE_2E),
    Rule(f'{CLASS_ABBR}.Rule_2F_LGCY', [
        is_vfuk,
        lnbts_actInterEnbDLCAggr_disabled,
        more_than_two_vf_carriers_in_lnbts,
        is_flexi
    ], RULE_2F),
    Rule(f'{CLASS_ABBR}.Rule_2G_LGCY', [
        is_vfuk,
        lnbts_actInterEnbDLCAggr_enabled,
        no_more_than_two_vf_carriers_in_csr,
        is_flexi
    ], RULE_2G),
    Rule(f'{CLASS_ABBR}.Rule_2H_LGCY', [
        is_vfuk,
        lnbts_actInterEnbDLCAggr_enabled,
        more_than_two_vf_carriers_in_csr,
        is_flexi
    ], RULE_2H)
]

RULE_2 = RuleGroup(f'{CLASS_ABBR}.Rule_2', RULES_2)

################################################################################
# RULE 3
################################################################################
RULE_3A = [Action({'n1PucchAn': 72})]
RULE_3B = [Action({'n1PucchAn': 108})]
RULE_3C = [Action({'n1PucchAn': 72})]
RULE_3D = [Action({'n1PucchAn': 108})]
RULE_3E = [Action({'n1PucchAn': 72})]
RULE_3F = [Action({'n1PucchAn': 108})]
RULE_3G = [Action({'n1PucchAn': 72})]
RULE_3H = [Action({'n1PucchAn': 108})]

RULES_3 = [
    Rule(f'{CLASS_ABBR}.Rule_3A', [
        is_tefuk,
        one_tef_carrier_in_lnbts,
        is_airscale
    ], RULE_3A),
    Rule(f'{CLASS_ABBR}.Rule_3B', [
        is_tefuk,
        more_than_one_tef_carrier_in_lnbts,
        is_airscale
    ], RULE_3B),
    Rule(f'{CLASS_ABBR}.Rule_3E', [
        is_vfuk,
        one_vf_carrier_in_lnbts,
        is_airscale
    ], RULE_3E),
    Rule(f'{CLASS_ABBR}.Rule_3F', [
        is_vfuk,
        more_than_one_vf_carrier_in_lnbts,
        is_airscale
    ], RULE_3F),

    Rule(f'{CLASS_ABBR}.Rule_3A_LGCY', [
        is_tefuk,
        lnbts_actInterEnbDLCAggr_disabled,
        one_tef_carrier_in_lnbts,
        is_flexi
    ], RULE_3A),
    Rule(f'{CLASS_ABBR}.Rule_3B_LGCY', [
        is_tefuk,
        lnbts_actInterEnbDLCAggr_disabled,
        more_than_one_tef_carrier_in_lnbts,
        is_flexi
    ], RULE_3B),
    Rule(f'{CLASS_ABBR}.Rule_3C_LGCY', [
        is_tefuk,
        lnbts_actInterEnbDLCAggr_enabled,
        one_tef_carrier_in_csr,
        is_flexi
    ], RULE_3C),
    Rule(f'{CLASS_ABBR}.Rule_3D_LGCY', [
        is_tefuk,
        lnbts_actInterEnbDLCAggr_enabled,
        more_than_one_tef_carrier_in_csr,
        is_flexi
    ], RULE_3D),

    Rule(f'{CLASS_ABBR}.Rule_3E_LGCY', [
        is_vfuk,
        lnbts_actInterEnbDLCAggr_disabled,
        one_vf_carrier_in_lnbts,
        is_flexi
    ], RULE_3E),
    Rule(f'{CLASS_ABBR}.Rule_3F_LGCY', [
        is_vfuk,
        lnbts_actInterEnbDLCAggr_disabled,
        more_than_one_vf_carrier_in_lnbts,
        is_flexi
    ], RULE_3F),
    Rule(f'{CLASS_ABBR}.Rule_3G_LGCY', [
        is_vfuk,
        lnbts_actInterEnbDLCAggr_enabled,
        one_vf_carrier_in_csr,
        is_flexi
    ], RULE_3G),
    Rule(f'{CLASS_ABBR}.Rule_3H_LGCY', [
        is_vfuk,
        lnbts_actInterEnbDLCAggr_enabled,
        more_than_one_vf_carrier_in_csr,
        is_flexi
    ], RULE_3H)
]

RULE_3 = RuleGroup(f'{CLASS_ABBR}.Rule_3', RULES_3)

################################################################################
################################################################################

RULES = [RULE_1, RULE_2, RULE_3]

################################################################################
################################################################################


class RuleSetMPUCCH_FDD(RuleSet):

    def apply(self):
        fact = Fact(self.data)

        if is_fdd.evaluate(fact):
            rules = copy.deepcopy(RULES)
            self.single_instance(rules, fact, 0)
