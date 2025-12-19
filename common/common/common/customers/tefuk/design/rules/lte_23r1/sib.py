import copy
import logging

from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import (Action, Fact, Rule,
                                                        RuleGroup)
from common.customers.tefuk.design.rules.engine.conditions import (
    any_cell_has_5g_anchor, co_sited_nr5g_standalone, co_sited_nr700,
    co_sited_vf_nr5g, co_sited_vf_u900, co_sited_vf_u2100, is_airscale,
    is_l700, is_l800, is_l900, is_l1800, is_l2100, is_l2100_10mhz, is_l2300_c1,
    is_l2300_c2, is_l2600, is_nbiot, is_not_l700, is_not_l800, is_not_l900,
    is_not_l1800, is_not_l2100, is_not_nbiot, is_not_small_cell, is_not_tdd,
    is_small_cell, is_tefuk, is_vfuk, l900_co_sited, no_cell_has_5g_anchor,
    no_co_sited_nr5g_standalone, no_co_sited_vf_u900, no_co_sited_vf_u2100,
    only_vf_cells_in_lnbts, tef_cells_in_lnbts, vf_cells_in_lnbts)

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'SIB'

################################################################################
# RULE 1
################################################################################
RULE_1N = [Action({
    'cellReSelPrio': 4,
    'pMaxOwnCell': 23,
    'modPeriodCoeff': 2
})]
RULE_1A = [Action({
    'cellReSelPrio': 4,
    'pMaxOwnCell': 23,
    'modPeriodCoeff': 2
})]
RULE_1B = [Action({
    'cellReSelPrio': 4,
    'pMaxOwnCell': 23,
    'modPeriodCoeff': 0
})]
RULE_1C = [Action({
    'cellReSelPrio': 4,
    'pMaxOwnCell': 23,
    'modPeriodCoeff': 0
})]
RULE_1CC = [Action({
    'cellReSelPrio': 6,
    'pMaxOwnCell': 23,
    'modPeriodCoeff': 0
})]
RULE_1D = [Action({
    'cellReSelPrio': 5,
    'pMaxOwnCell': 23,
    'modPeriodCoeff': 0
})]
RULE_1J = [Action({
    'cellReSelPrio': 6,
    'pMaxOwnCell': '',
    'modPeriodCoeff': 0
})]
RULE_1K = [Action({
    'cellReSelPrio': 6,
    'pMaxOwnCell': '',
    'modPeriodCoeff': 0
})]
RULE_1F = [Action({'cellReSelPrio': 4})]
RULE_1L = [Action({'cellReSelPrio': 4})]
RULE_1M = [Action({'cellReSelPrio': 4})]
RULE_1G = [Action({'cellReSelPrio': 3})]
RULE_1H = [Action({'cellReSelPrio': 5})]
RULE_1I = [Action({'cellReSelPrio': 6})]

RULES_1 = [
    Rule(f'{CLASS_ABBR}.Rule_1N', [is_tefuk, is_l700], RULE_1N),
    Rule(f'{CLASS_ABBR}.Rule_1A', [is_tefuk, is_l800], RULE_1A),
    Rule(f'{CLASS_ABBR}.Rule_1B', [is_tefuk, is_l900], RULE_1B),
    Rule(f'{CLASS_ABBR}.Rule_1C', [
         is_tefuk, is_l1800, is_not_small_cell], RULE_1C),
    Rule(f'{CLASS_ABBR}.Rule_1CC', [
         is_tefuk, is_l1800, is_small_cell, is_airscale], RULE_1CC),
    Rule(f'{CLASS_ABBR}.Rule_1D', [is_tefuk, is_l2100_10mhz], RULE_1D),
    Rule(f'{CLASS_ABBR}.Rule_1J', [is_tefuk, is_l2300_c1], RULE_1J),
    Rule(f'{CLASS_ABBR}.Rule_1K', [is_tefuk, is_l2300_c2], RULE_1K),
    Rule(f'{CLASS_ABBR}.Rule_1F', [is_vfuk, is_l800, is_not_nbiot], RULE_1F),
    Rule(f'{CLASS_ABBR}.Rule_1L', [is_vfuk, is_l800, is_nbiot], RULE_1L),
    Rule(f'{CLASS_ABBR}.Rule_1M', [is_vfuk, is_l900], RULE_1M),
    Rule(f'{CLASS_ABBR}.Rule_1G', [is_vfuk, is_l1800], RULE_1G),
    Rule(f'{CLASS_ABBR}.Rule_1H', [is_vfuk, is_l2100], RULE_1H),
    Rule(f'{CLASS_ABBR}.Rule_1I', [is_vfuk, is_l2600], RULE_1I)
]

RULE_1 = RuleGroup(f'{CLASS_ABBR}.Rule_1', RULES_1)

################################################################################
# RULE 2
################################################################################
RULE_2A = [Action({'primPlmnUpperLayerIndicationR15': ''})]
RULE_2B = [Action({'primPlmnUpperLayerIndicationR15': 0})]
RULE_2D = [Action({'primPlmnUpperLayerIndicationR15': 1})]
RULE_2E = [Action({'primPlmnUpperLayerIndicationR15': 1})]
RULE_2C = [Action({'primPlmnUpperLayerIndicationR15': 1})]

RULES_2 = [
    Rule(f'{CLASS_ABBR}.Rule_2A', [no_cell_has_5g_anchor], RULE_2A),
    Rule(f'{CLASS_ABBR}.Rule_2B', [
        is_tefuk,
        is_not_l1800,
        is_not_l2100,
        any_cell_has_5g_anchor,
        co_sited_nr700
    ], RULE_2B),
    Rule(f'{CLASS_ABBR}.Rule_2D', [
        is_tefuk,
        is_not_l1800,
        is_not_l2100,
        is_not_tdd,
        any_cell_has_5g_anchor
    ], RULE_2D),
    Rule(f'{CLASS_ABBR}.Rule_2E', [
        is_tefuk,
        is_not_l700,
        is_not_l800,
        is_not_l900,
        is_not_tdd,
        any_cell_has_5g_anchor
    ], RULE_2E),
    Rule(f'{CLASS_ABBR}.Rule_2C', [is_vfuk, co_sited_vf_nr5g], RULE_2C)
]

RULE_2 = RuleGroup(f'{CLASS_ABBR}.Rule_2', RULES_2)

################################################################################
# RULE 3
################################################################################
RULE_3A = [Action({'primPlmnCellres': 1})]
RULE_3B = [Action({'primPlmnCellres': 0})]

RULES_3 = [
    Rule(f'{CLASS_ABBR}.Rule_3A', [
         vf_cells_in_lnbts, tef_cells_in_lnbts], RULE_3A),
    Rule(f'{CLASS_ABBR}.Rule_3B', [only_vf_cells_in_lnbts], RULE_3B)
]

RULE_3 = RuleGroup(f'{CLASS_ABBR}.Rule_3', RULES_3)

################################################################################
# RULE 4
################################################################################
RULE_4A = [Action({
    'sibSchedulingList': {
        '0': {
            'siMessagePeriodicity': 1,
            'siMessageRepetition': 1,
            'siMessageSibType': 3
        },
        '1': {
            'siMessagePeriodicity': 1,
            'siMessageRepetition': 1,
            'siMessageSibType': 4
        },
        '2': {
            'siMessagePeriodicity': 1,
            'siMessageRepetition': 1,
            'siMessageSibType': 5
        },
        '3': {
            'siMessagePeriodicity': 1,
            'siMessageRepetition': 1,
            'siMessageSibType': 9
        }
    }
})]
RULE_4B = [Action({
    'sibSchedulingList': {
        '0': {
            'siMessagePeriodicity': 1,
            'siMessageRepetition': 1,
            'siMessageSibType': 3
        },
        '1': {
            'siMessagePeriodicity': 1,
            'siMessageRepetition': 1,
            'siMessageSibType': 5
        },
        '2': {
            'siMessagePeriodicity': 1,
            'siMessageRepetition': 1,
            'siMessageSibType': 9
        }
    }
})]

RULES_4 = [
    Rule(f'{CLASS_ABBR}.Rule_4A', [is_vfuk, co_sited_vf_u900], RULE_4A),
    Rule(f'{CLASS_ABBR}.Rule_4A', [is_vfuk, co_sited_vf_u2100], RULE_4A),
    Rule(f'{CLASS_ABBR}.Rule_4B', [is_vfuk, no_co_sited_vf_u900], RULE_4B),
    Rule(f'{CLASS_ABBR}.Rule_4B', [is_vfuk, no_co_sited_vf_u2100], RULE_4B)
]

RULE_4 = RuleGroup(f'{CLASS_ABBR}.Rule_4', RULES_4)

################################################################################
# RULE 5
################################################################################
RULE_5A = [Action({
    'sibSchedulingList': {
        '0': {
            'siMessagePeriodicity': 1,
            'siMessageRepetition': 1,
            'siMessageSibType': 3
        },
        '1': {
            'siMessagePeriodicity': 1,
            'siMessageRepetition': 1,
            'siMessageSibType': 4
        },
        '2': {
            'siMessagePeriodicity': 1,
            'siMessageRepetition': 1,
            'siMessageSibType': 5
        },
        '3': {
            'siMessagePeriodicity': 1,
            'siMessageRepetition': 1,
            'siMessageSibType': 9
        },
        '3': {
            'siMessagePeriodicity': 1,
            'siMessageRepetition': 1,
            'siMessageSibType': 16
        }
    }
})]
RULE_5B = [Action({
    'sibSchedulingList': {
        '0': {
            'siMessagePeriodicity': 1,
            'siMessageRepetition': 1,
            'siMessageSibType': 3
        },
        '1': {
            'siMessagePeriodicity': 1,
            'siMessageRepetition': 1,
            'siMessageSibType': 4
        },
        '2': {
            'siMessagePeriodicity': 1,
            'siMessageRepetition': 1,
            'siMessageSibType': 5
        },
        '3': {
            'siMessagePeriodicity': 1,
            'siMessageRepetition': 1,
            'siMessageSibType': 9
        }
    }
})]

RULES_5 = [
    Rule(f'{CLASS_ABBR}.Rule_5A', [
         is_tefuk, co_sited_nr5g_standalone], RULE_5A),
    Rule(f'{CLASS_ABBR}.Rule_5B', [
         is_tefuk, no_co_sited_nr5g_standalone], RULE_5B)
]

RULE_5 = RuleGroup(f'{CLASS_ABBR}.Rule_5', RULES_5)

################################################################################
# RULE 1 Extra
################################################################################
RULE_1AA = [Action({'cellReSelPrio': 3})]

RULES_1_EXTRA = [
    Rule(f'{CLASS_ABBR}.Rule_1AA', [
         is_tefuk, is_l800, l900_co_sited], RULE_1AA)
]

RULE_1_EXTRA = RuleGroup(f'{CLASS_ABBR}.Rule_1_Extra', RULES_1_EXTRA)

################################################################################
################################################################################

RULES = [RULE_1, RULE_2, RULE_3, RULE_4, RULE_5, RULE_1_EXTRA]

################################################################################
################################################################################


class RuleSetSIB(RuleSet):

    def apply(self):
        fact = Fact(self.data)
        rules = copy.deepcopy(RULES)
        self.single_instance(rules, fact, '0')
