import copy
import logging

from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import Fact
from common.customers.tefuk.design.rules.engine.conditions import (
    co_sited_nr5g_standalone, co_sited_nr700, co_sited_nr3400, co_sited_nr3700,
    co_sited_nr3700_40mhz, co_sited_nr3700_80mhz, is_l700, is_l800, is_l900,
    is_l1800, is_l2100, is_l2300, is_not_l800, is_tefuk, is_vfuk,
    l700_co_sited, l900_co_sited, l900_not_co_sited, no_co_sited_nr700,
    no_co_sited_nr3400, tef_u9_f3_co_sited, tef_u9_f3_not_co_sited,
    tef_u9_f4_co_sited, tef_u9_f4_not_co_sited, vf_u9_co_sited,
    vf_u9_not_co_sited)

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'REDRT'


class RuleSetREDRT(RuleSet):

    @property
    def instance_data(self):
        ########################################################################
        # INSTANCE RULES
        ########################################################################
        RULE_1A_2A = {
            '${instance}': 0,
            'redirFreqEutra': '',
            'redirFreqUtra': 2963,
            'redirGeranBandIndicator': '',
            'redirRat': 2,
            'csFallBPrio': 1,
            'emerCallPrio': 1,
            'redirectPrio': 1
        }
        RULE_1A_2B = {
            '${instance}': 0,
            'redirFreqEutra': '',
            'redirFreqUtra': 2963,
            'redirGeranBandIndicator': '',
            'redirRat': 2,
            'csFallBPrio': 4,
            'emerCallPrio': 4,
            'redirectPrio': 4
        }
        RULE_1B_2C = {
            '${instance}': 0,
            'redirFreqEutra': '',
            'redirFreqUtra': 2963,
            'redirGeranBandIndicator': '',
            'redirRat': 2,
            'csFallBPrio': 1,
            'emerCallPrio': 1,
            'redirectPrio': 4
        }
        RULE_1B_2D = {
            '${instance}': 0,
            'redirFreqEutra': '',
            'redirFreqUtra': 2963,
            'redirGeranBandIndicator': '',
            'redirRat': 2,
            'csFallBPrio': 4,
            'emerCallPrio': 4,
            'redirectPrio': 4
        }
        RULE_1C_2E = {
            '${instance}': 3,
            'redirFreqEutra': '',
            'redirFreqUtra': 3050,
            'redirGeranBandIndicator': '',
            'redirRat': 2,
            'csFallBPrio': 5,
            'emerCallPrio': 5,
            'redirectPrio': 5
        }
        RULE_1C_2F = {
            '${instance}': 3,
            'redirFreqEutra': '',
            'redirFreqUtra': 3050,
            'redirGeranBandIndicator': '',
            'redirRat': 2,
            'csFallBPrio': 1,
            'emerCallPrio': 2,
            'redirectPrio': 2
        }
        RULE_1D_2G = {
            '${instance}': 1,
            'redirFreqEutra': '',
            'redirFreqUtra': 10637,
            'redirGeranBandIndicator': '',
            'redirRat': 2,
            'csFallBPrio': 2,
            'emerCallPrio': 3,
            'redirectPrio': 3
        }
        RULE_1E_2H = {
            '${instance}': 4,
            'redirFreqEutra': 6400,
            'redirFreqUtra': '',
            'redirGeranBandIndicator': '',
            'redirRat': 0,
            'csFallBPrio': '',
            'emerCallPrio': '',
            'redirectPrio': 1
        }
        RULE_1F_2I = {
            '${instance}': 4,
            'redirFreqEutra': 6400,
            'redirFreqUtra': '',
            'redirGeranBandIndicator': '',
            'redirRat': 0,
            'csFallBPrio': '',
            'emerCallPrio': '',
            'redirectPrio': 6
        }
        RULE_1G_2J = {
            '${instance}': 5,
            'redirFreqEutra': 3725,
            'redirFreqUtra': '',
            'redirGeranBandIndicator': '',
            'redirRat': 0,
            'csFallBPrio': '',
            'emerCallPrio': '',
            'redirectPrio': 1
        }
        RULE_1O_2K = {
            '${instance}': 6,
            'redirFreqEutra': 9260,
            'redirFreqUtra': '',
            'redirGeranBandIndicator': '',
            'redirRat': 0,
            'csFallBPrio': '',
            'emerCallPrio': '',
            'redirectPrio': 1
        }
        RULE_1HA_2L = {
            '${instance}': 2,
            'redirFreqEutra': '',
            'redirFreqUtra': '',
            'redirGeranArfcnStructL': {str(idx): {'redirGeranArfcnValue': val} for idx, val in enumerate(range(101, 125))},
            'redirGeranBandIndicator': 0,
            'redirRat': 1,
            'csFallBPrio': 6,
            'emerCallPrio': 6,
            'redirectPrio': 6
        }
        RULE_1HB_2L = {
            '${instance}': 2,
            'redirFreqEutra': '',
            'redirFreqUtra': '',
            'redirGeranArfcnStructL': {str(idx): {'redirGeranArfcnValue': val} for idx, val in enumerate(range(113, 125))},
            'redirGeranBandIndicator': 0,
            'redirRat': 1,
            'csFallBPrio': 6,
            'emerCallPrio': 6,
            'redirectPrio': 6
        }
        RULE_1I_2M = {
            '${instance}': 0,
            'redirFreqEutra': '',
            'redirFreqUtra': 2938,
            'redirGeranBandIndicator': '',
            'redirRat': 2,
            'csFallBPrio': 1,
            'emerCallPrio': 1,
            'redirectPrio': 1
        }
        RULE_1I_2N = {
            '${instance}': 0,
            'redirFreqEutra': '',
            'redirFreqUtra': 2938,
            'redirGeranBandIndicator': '',
            'redirRat': 2,
            'csFallBPrio': 2,
            'emerCallPrio': 2,
            'redirectPrio': 2
        }
        RULE_1J_2O = {
            '${instance}': 3,
            'redirFreqEutra': '',
            'redirFreqUtra': 3012,
            'redirGeranBandIndicator': '',
            'redirRat': 2,
            'csFallBPrio': 1,
            'emerCallPrio': 4,
            'redirectPrio': 4
        }
        RULE_1J_2P = {
            '${instance}': 3,
            'redirFreqEutra': '',
            'redirFreqUtra': 3012,
            'redirGeranBandIndicator': '',
            'redirRat': 2,
            'csFallBPrio': 2,
            'emerCallPrio': 4,
            'redirectPrio': 4
        }
        RULE_1L_2Q = {
            '${instance}': 1,
            'redirFreqEutra': '',
            'redirFreqUtra': 10687,
            'redirGeranBandIndicator': '',
            'redirRat': 2,
            'csFallBPrio': 3,
            'emerCallPrio': 3,
            'redirectPrio': 2
        }
        RULE_1L_2R = {
            '${instance}': 1,
            'redirFreqEutra': '',
            'redirFreqUtra': 10687,
            'redirGeranBandIndicator': '',
            'redirRat': 2,
            'csFallBPrio': 3,
            'emerCallPrio': 3,
            'redirectPrio': 3
        }
        RULE_1M_2S = {
            '${instance}': 2,
            'redirFreqEutra': '',
            'redirFreqUtra': '',
            'redirGeranArfcnStructL': {str(idx): {'redirGeranArfcnValue': val} for idx, val in enumerate(range(1, 13))},
            'redirGeranBandIndicator': 0,
            'redirRat': 1,
            'csFallBPrio': 2,
            'emerCallPrio': 2,
            'redirectPrio': 2
        }
        RULE_1M_2T = {
            '${instance}': 2,
            'redirFreqEutra': '',
            'redirFreqUtra': '',
            'redirGeranArfcnStructL': {str(idx): {'redirGeranArfcnValue': val} for idx, val in enumerate(range(1, 13))},
            'redirGeranBandIndicator': 0,
            'redirRat': 1,
            'csFallBPrio': 1,
            'emerCallPrio': 1,
            'redirectPrio': 1
        }
        RULE_1P_2U = {
            '${instance}': 9,
            'redirFreqEutra': '',
            'redirFreqUtra': '',
            'redirGeranBandIndicator': '',
            'redirRat': 6,
            'carrierFreqNrCell': 634656,
            'ssbDuration': 1,
            'ssbOffset': 0,
            'ssbPeriodicity': 2,
            'ssbSubcarrierSpacing': 30,
            'csFallBPrio': '',
            'emerCallPrio': '',
            'redirectPrio': 8
        }
        RULE_1Q_2U = {
            '${instance}': 9,
            'redirFreqEutra': '',
            'redirFreqUtra': '',
            'redirGeranBandIndicator': '',
            'redirRat': 6,
            'carrierFreqNrCell': 651936,
            'ssbDuration': 1,
            'ssbOffset': 0,
            'ssbPeriodicity': 2,
            'ssbSubcarrierSpacing': 30,
            'csFallBPrio': '',
            'emerCallPrio': '',
            'redirectPrio': 8
        }
        RULE_1R_2U = {
            '${instance}': 9,
            'redirFreqEutra': '',
            'redirFreqUtra': '',
            'redirGeranBandIndicator': '',
            'redirRat': 6,
            'carrierFreqNrCell': 650592,
            'ssbDuration': 1,
            'ssbOffset': 0,
            'ssbPeriodicity': 2,
            'ssbSubcarrierSpacing': 30,
            'csFallBPrio': '',
            'emerCallPrio': '',
            'redirectPrio': 8
        }
        RULE_1S_2U = {
            '${instance}': 9,
            'redirFreqEutra': '',
            'redirFreqUtra': '',
            'redirGeranBandIndicator': '',
            'redirRat': 6,
            'carrierFreqNrCell': 152690,
            'ssbDuration': 1,
            'ssbOffset': 0,
            'ssbPeriodicity': 2,
            'ssbSubcarrierSpacing': 15,
            'csFallBPrio': '',
            'emerCallPrio': '',
            'redirectPrio': 8
        }

        ########################################################################
        # INSTANCE CREATION LOGIC/DATA
        ########################################################################
        INSTANCE_DATA = [
            ([is_tefuk, is_l800, tef_u9_f3_co_sited], RULE_1A_2A, []),
            ([is_tefuk, is_l800, tef_u9_f3_not_co_sited], RULE_1A_2B, []),
            ([is_tefuk, is_not_l800, tef_u9_f3_co_sited], RULE_1B_2C, []),
            ([is_tefuk, is_not_l800, tef_u9_f3_not_co_sited], RULE_1B_2D, []),
            ([is_tefuk, tef_u9_f4_co_sited], RULE_1C_2E, []),
            ([is_tefuk, tef_u9_f4_not_co_sited], RULE_1C_2F, []),
            ([is_tefuk], RULE_1D_2G, []),
            ([is_tefuk, is_l1800], RULE_1E_2H, []),
            ([is_tefuk, is_l2100], RULE_1E_2H, []),
            ([is_tefuk, is_l2300], RULE_1E_2H, []),
            ([is_tefuk, is_l700], RULE_1F_2I, []),
            ([is_tefuk, is_l900], RULE_1F_2I, []),
            ([is_tefuk, is_l1800, l900_co_sited], RULE_1G_2J, []),
            ([is_tefuk, is_l2100, l900_co_sited], RULE_1G_2J, []),
            ([is_tefuk, is_l2300, l900_co_sited], RULE_1G_2J, []),
            ([is_tefuk, is_l1800, l700_co_sited], RULE_1O_2K, []),
            ([is_tefuk, is_l2100, l700_co_sited], RULE_1O_2K, []),
            ([is_tefuk, is_l2300, l700_co_sited], RULE_1O_2K, []),
            ([is_tefuk, l900_not_co_sited], RULE_1HA_2L, []),
            ([is_tefuk, l900_co_sited], RULE_1HB_2L, []),
            ([is_vfuk, vf_u9_co_sited], RULE_1I_2M, []),
            ([is_vfuk, vf_u9_not_co_sited], RULE_1I_2N, []),
            ([is_vfuk, vf_u9_co_sited], RULE_1J_2O, []),
            ([is_vfuk, vf_u9_not_co_sited], RULE_1J_2P, []),
            ([is_vfuk, vf_u9_co_sited], RULE_1L_2Q, []),
            ([is_vfuk, vf_u9_not_co_sited], RULE_1L_2R, []),
            ([is_vfuk, vf_u9_co_sited], RULE_1M_2S, []),
            ([is_vfuk, vf_u9_not_co_sited], RULE_1M_2T, []),
            ([is_tefuk, co_sited_nr3400, no_co_sited_nr3400,
              no_co_sited_nr700], RULE_1P_2U, []),
            ([is_tefuk, co_sited_nr3700_40mhz,  no_co_sited_nr3400,
              no_co_sited_nr700], RULE_1Q_2U, []),
            ([is_tefuk, co_sited_nr3700_80mhz,  no_co_sited_nr3400,
              no_co_sited_nr700], RULE_1R_2U, []),
            ([is_tefuk, co_sited_nr700], RULE_1S_2U, [])
        ]

        return INSTANCE_DATA

    def apply(self):

        fact = Fact(self.data)
        instance_data = copy.deepcopy(self.instance_data)

        self.multiple_instances(CLASS_ABBR, instance_data, fact)
