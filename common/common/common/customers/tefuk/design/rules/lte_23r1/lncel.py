import copy
import logging

from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import (Action, Condition,
                                                        Fact, Rule, RuleGroup)
from common.customers.tefuk.design.rules.engine.conditions import (
    any_cell_in_sector_has_5g_relationship, any_tdd_cells_in_node,
    co_sited_nr5g_standalone, co_sited_tef_nr5g, co_sited_vf_nr5g,
    cpri_iq_compression_disabled, cpri_iq_compression_enabled,
    dual_tdd_carrier_in_lnbts, fewer_than_three_non_l2300_carriers_in_lnbts,
    fewer_than_three_vf_carriers_in_lnbts, is_airscale, is_dss, is_false,
    is_flexi, is_l700, is_l700_or_l900_or_l2100, is_l800, is_l800_or_l900,
    is_l900, is_l1800, is_l2100, is_l2100_10mhz, is_l2300, is_l2300_c1,
    is_l2300_c2, is_l2600, is_macro_cell, is_mimo_2x2, is_mimo_4x4,
    is_mimo_8x8, is_nbiot, is_not_dss, is_not_l800_or_l2300, is_not_l2300,
    is_not_nbiot, is_not_rc3, is_rc3, is_small_cell, is_tefuk, is_true,
    is_vfuk, lnbts_actInterEnbDLCAggr_disabled,
    lnbts_actInterEnbDLCAggr_enabled, more_than_one_tef_carrier_in_lnbts,
    more_than_two_non_l2300_carriers_in_lnbts,
    no_cell_in_sector_has_5g_relationship, no_co_sited_nr5g_standalone,
    no_co_sited_tef_nr5g, no_co_sited_vf_nr5g, one_tef_carrier_in_lnbts,
    only_vf_cells_in_lnbts, single_tdd_carrier_in_lnbts, tef_cells_in_lnbts,
    three_non_l2300_carriers_in_csr, three_vf_carriers_in_lnbts,
    three_vf_fdd_carriers_in_csr, two_non_l2300_carriers_in_csr,
    two_vf_fdd_carriers_in_csr, vf_nbiot_in_lnbts, vf_nbiot_not_in_lnbts)

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'LNCEL'

################################################################################
# RULE 1
################################################################################

RULE_1A = [Action({
    'a2TimeToTriggerActInterFreqMeas': 9,
    'filterCoefficientRSRQ': 4,
    'nomNumPrbNonGbr': 200,
    'threshold2WcdmaQci1': 20,
    'dlsDciCch': 1,
    'cellType': 3,
    'pdcchUlDlBal': 10
})]
RULE_1M = [Action({
    'a2TimeToTriggerActInterFreqMeas': 9,
    'filterCoefficientRSRQ': 10,
    'nomNumPrbNonGbr': 200,
    'threshold2WcdmaQci1': 20,
    'dlsDciCch': 0,
    'cellType': 3,
    'pdcchUlDlBal': 10
})]
RULE_1B = [Action({
    'a2TimeToTriggerActInterFreqMeas': 9,
    'filterCoefficientRSRQ': 10,
    'nomNumPrbNonGbr': 200,
    'threshold2WcdmaQci1': 20,
    'dlsDciCch': 0,
    'cellType': 3,
    'pdcchUlDlBal': 10
})]
RULE_1BB = [Action({
    'a2TimeToTriggerActInterFreqMeas': 11,
    'filterCoefficientRSRQ': 10,
    'nomNumPrbNonGbr': 100,
    'threshold2WcdmaQci1': 0,
    'dlsDciCch': 0,
    'cellType': 3,
    'pdcchUlDlBal': 10
})]
RULE_1C = [Action({
    'a2TimeToTriggerActInterFreqMeas': 11,
    'filterCoefficientRSRQ': 4,
    'nomNumPrbNonGbr': 100,
    'threshold2WcdmaQci1': 0,
    'dlsDciCch': 0,
    'cellType': 0,
    'pdcchUlDlBal': 10
})]
RULE_1CC = [Action({
    'a2TimeToTriggerActInterFreqMeas': 11,
    'filterCoefficientRSRQ': 10,
    'nomNumPrbNonGbr': 200,
    'threshold2WcdmaQci1': 0,
    'dlsDciCch': 0,
    'cellType': 3,
    'pdcchUlDlBal': 10
})]
RULE_1D = [Action({
    'a2TimeToTriggerActInterFreqMeas': 11,
    'filterCoefficientRSRQ': 10,
    'nomNumPrbNonGbr': 200,
    'threshold2WcdmaQci1': 0,
    'dlsDciCch': 0,
    'cellType': 0,
    'pdcchUlDlBal': 10
})]
RULE_1E = [Action({
    'a2TimeToTriggerActInterFreqMeas': 11,
    'filterCoefficientRSRQ': 10,
    'nomNumPrbNonGbr': 100,
    'threshold2WcdmaQci1': 0,
    'dlsDciCch': 0,
    'cellType': 3,
    'pdcchUlDlBal': 15
})]
RULE_1K = [Action({
    'nomNumPrbNonGbr': 200,
    'threshold2a': 18,
    'threshold2aQci1': 20,
    'threshold2InterFreq': 18,
    'threshold2InterFreqQci1': 20,
    'threshold2Wcdma': '',
    'threshold2WcdmaQci1': '',
    'a1ReportInterval': '',
    'a2TimeToTriggerMobRsrq': '',
    'hysThreshold2MobRsrq': '',
    'threshold2MobRsrq': '',
    'threshold2aRsrq': '',
    'a2TimeToTriggerRedirectRsrq': '',
    'hysThreshold4Rsrq': '',
    'threshold4Rsrq': '',
    'enableCovHo': 0,
    'tgtThreshPrId': 1
})]
RULE_1F = [Action({
    'threshold2a': 24,
    'threshold2aQci1': 28,
    'threshold2InterFreq': 21,
    'threshold2InterFreqQci1': 25,
    'threshold2Wcdma': 21,
    'threshold2WcdmaQci1': 25,
    'a1ReportInterval': '',
    'a2TimeToTriggerMobRsrq': '',
    'hysThreshold2MobRsrq': '',
    'threshold2MobRsrq': '',
    'threshold2aRsrq': '',
    'a2TimeToTriggerRedirectRsrq': '',
    'hysThreshold4Rsrq': '',
    'threshold4Rsrq': '',
    'enableCovHo': 0,
    'tgtThreshPrId': 1
})]
RULE_1G = [Action({
    'nomNumPrbNonGbr': 200,
    'threshold2a': 18,
    'threshold2aQci1': 20,
    'threshold2InterFreq': 18,
    'threshold2InterFreqQci1': 20,
    'threshold2Wcdma': '',
    'threshold2WcdmaQci1': '',
    'a1ReportInterval': 4,
    'a2TimeToTriggerMobRsrq': 11,
    'hysThreshold2MobRsrq': 0,
    'threshold2MobRsrq': 5,
    'threshold2aRsrq': 9,
    'a2TimeToTriggerRedirectRsrq': 9,
    'hysThreshold4Rsrq': 0,
    'threshold4Rsrq': -39,
    'enableCovHo': 1,
    'tgtThreshPrId': 1
})]
RULE_1H = [Action({
    'threshold2a': 28,
    'threshold2aQci1': 28,
    'threshold2InterFreq': 25,
    'threshold2InterFreqQci1': 25,
    'threshold2Wcdma': 21,
    'threshold2WcdmaQci1': 25,
    'a1ReportInterval': 4,
    'a2TimeToTriggerMobRsrq': 11,
    'hysThreshold2MobRsrq': 0,
    'threshold2MobRsrq': 5,
    'threshold2aRsrq': 9,
    'a2TimeToTriggerRedirectRsrq': 9,
    'hysThreshold4Rsrq': 0,
    'threshold4Rsrq': -39,
    'enableCovHo': 1,
    'tgtThreshPrId': 1
})]
RULE_1I = [Action({
    'nomNumPrbNonGbr': 100,
    'threshold2a': 24,
    'threshold2aQci1': 24,
    'threshold2InterFreq': 22,
    'threshold2InterFreqQci1': 22,
    'threshold2Wcdma': '',
    'threshold2WcdmaQci1': '',
    'a1ReportInterval': 4,
    'a2TimeToTriggerMobRsrq': 11,
    'hysThreshold2MobRsrq': 0,
    'threshold2MobRsrq': 2,
    'threshold2aRsrq': 3,
    'a2TimeToTriggerRedirectRsrq': 9,
    'hysThreshold4Rsrq': 0,
    'threshold4Rsrq': -39,
    'enableCovHo': 0,
    'tgtThreshPrId': ''
})]
RULE_1J = [Action({
    'nomNumPrbNonGbr': 100,
    'threshold2a': 24,
    'threshold2aQci1': 24,
    'threshold2InterFreq': 22,
    'threshold2InterFreqQci1': 22,
    'threshold2Wcdma': '',
    'threshold2WcdmaQci1': '',
    'a1ReportInterval': 4,
    'a2TimeToTriggerMobRsrq': 11,
    'hysThreshold2MobRsrq': 0,
    'threshold2MobRsrq': 2,
    'threshold2aRsrq': 3,
    'a2TimeToTriggerRedirectRsrq': 9,
    'hysThreshold4Rsrq': 0,
    'threshold4Rsrq': -39,
    'enableCovHo': 0,
    'tgtThreshPrId': ''
})]
RULE_1L = [Action({
    'nomNumPrbNonGbr': 100,
    'threshold2a': 24,
    'threshold2aQci1': 24,
    'threshold2InterFreq': 22,
    'threshold2InterFreqQci1': 22,
    'threshold2Wcdma': '',
    'threshold2WcdmaQci1': '',
    'a1ReportInterval': 4,
    'a2TimeToTriggerMobRsrq': 11,
    'hysThreshold2MobRsrq': 0,
    'threshold2MobRsrq': 2,
    'threshold2aRsrq': 3,
    'a2TimeToTriggerRedirectRsrq': 9,
    'hysThreshold4Rsrq': 0,
    'threshold4Rsrq': -39,
    'enableCovHo': 0,
    'tgtThreshPrId': ''
})]

RULES_1 = [
    Rule(f'{CLASS_ABBR}.Rule_1A', [is_tefuk, is_l800], RULE_1A),
    Rule(f'{CLASS_ABBR}.Rule_1M', [is_tefuk, is_l700], RULE_1M),
    Rule(f'{CLASS_ABBR}.Rule_1B', [is_tefuk, is_l900], RULE_1B),
    Rule(f'{CLASS_ABBR}.Rule_1BB', [
         is_tefuk, is_l1800, is_macro_cell], RULE_1BB),
    Rule(f'{CLASS_ABBR}.Rule_1C', [
         is_tefuk, is_l1800, is_airscale, is_small_cell], RULE_1C),
    Rule(f'{CLASS_ABBR}.Rule_1CC', [is_tefuk, is_l2100_10mhz], RULE_1CC),
    Rule(f'{CLASS_ABBR}.Rule_1D', [
         is_tefuk, is_l2100, is_small_cell], RULE_1D),
    Rule(f'{CLASS_ABBR}.Rule_1E', [is_tefuk, is_l2300], RULE_1E),
    Rule(f'{CLASS_ABBR}.Rule_1K', [
         is_vfuk, is_not_rc3, is_l800_or_l900], RULE_1K),
    Rule(f'{CLASS_ABBR}.Rule_1F', [is_vfuk, is_not_rc3, is_nbiot], RULE_1F),
    Rule(f'{CLASS_ABBR}.Rule_1G', [is_vfuk, is_rc3, is_l800_or_l900], RULE_1G),
    Rule(f'{CLASS_ABBR}.Rule_1H', [is_vfuk, is_rc3, is_nbiot], RULE_1H),
    Rule(f'{CLASS_ABBR}.Rule_1I', [is_vfuk, is_l1800], RULE_1I),
    Rule(f'{CLASS_ABBR}.Rule_1J', [is_vfuk, is_l2100], RULE_1J),
    Rule(f'{CLASS_ABBR}.Rule_1L', [is_vfuk, is_l2600], RULE_1L)
]

RULE_1 = RuleGroup(f'{CLASS_ABBR}.Rule_1', RULES_1)

################################################################################
# RULE 1 extra (ma, ba, cca, mb, bb, ccb)
################################################################################
RULE_1MA_1BA_1CCA = [Action({'dlsDciCch': 1})]
RULE_1MB_1BB_1CCB = [Action({'dlsDciCch': 0})]

RULES_1_EXTRA = [
    Rule(f'{CLASS_ABBR}.Rule_1MA_1BA_1CCA', [
         is_tefuk, is_l700_or_l900_or_l2100, is_dss], RULE_1MA_1BA_1CCA),
    Rule(f'{CLASS_ABBR}.Rule_1MB_1BB_1CCB', [
         is_tefuk, is_l700_or_l900_or_l2100, is_not_dss], RULE_1MB_1BB_1CCB)
]

RULE_1_EXTRA = RuleGroup(f'{CLASS_ABBR}.Rule_1_extra', RULES_1_EXTRA)

################################################################################
# RULE 19
################################################################################
RULE_19A = [Action({
    'lteNrDssMode': 3,
    'drxProfile101drxOnDuratT': 10,
    'drxProfile101drxRetransT': 16,
    'drxProfile103drxOnDuratT': 10
})]
RULE_19B = [Action({
    'lteNrDssMode': 0,
    'drxProfile101drxOnDuratT': 6,
    'drxProfile101drxRetransT': 4,
    'drxProfile103drxOnDuratT': 6
})]

RULES_19 = [
    Rule(f'{CLASS_ABBR}.Rule_19A', [is_dss], RULE_19A),
    Rule(f'{CLASS_ABBR}.Rule_19B', [is_not_dss], RULE_19B)
]

RULE_19 = RuleGroup(f'{CLASS_ABBR}.Rule_19', RULES_19)


################################################################################
# RULE 2 (Airscale)
################################################################################
RULE_2A = [Action({'maxNumScells': 1})]
RULE_2B = [Action({'maxNumScells': 2})]
RULE_2A2 = [Action({'maxNumScells': 1})]
RULE_2E = [Action({'maxNumScells': 1})]
RULE_2F = [Action({'maxNumScells': 2})]

RULES_2 = [
    Rule(f'{CLASS_ABBR}.Rule_2A', [
        is_tefuk,
        is_not_l2300,
        fewer_than_three_non_l2300_carriers_in_lnbts,
        is_airscale
    ], RULE_2A),

    Rule(f'{CLASS_ABBR}.Rule_2B', [
        is_tefuk,
        is_not_l2300,
        more_than_two_non_l2300_carriers_in_lnbts,
        is_airscale
    ], RULE_2B),

    Rule(f'{CLASS_ABBR}.Rule_2A2', [
        is_tefuk,
        is_l2300,
        is_airscale
    ], RULE_2A2),

    Rule(f'{CLASS_ABBR}.Rule_2E', [
        is_vfuk,
        fewer_than_three_vf_carriers_in_lnbts,
        is_airscale
    ], RULE_2E),
    Rule(f'{CLASS_ABBR}.Rule_2F', [
        is_vfuk,
        three_vf_carriers_in_lnbts,
        is_airscale], RULE_2F)
]

RULE_2 = RuleGroup(f'{CLASS_ABBR}.Rule_2', RULES_2)


################################################################################
# RULE 2 (legacy)
################################################################################
RULE_2A_LGCY = [Action({'maxNumScells': 1})]
RULE_2B_LGCY = [Action({'maxNumScells': 2})]
RULE_2A2_LGCY = [Action({'maxNumScells': 1})]
RULE_2C_LGCY = [Action({'maxNumScells': 1})]
RULE_2D_LGCY = [Action({'maxNumScells': 2})]
RULE_2E_LGCY = [Action({'maxNumScells': 1})]
RULE_2F_LGCY = [Action({'maxNumScells': 2})]
RULE_2G_LGCY = [Action({'maxNumScells': 1})]
RULE_2H_LGCY = [Action({'maxNumScells': 2})]

RULES_2_LGCY = [
    Rule(f'{CLASS_ABBR}.Rule_2A_LGCY', [
        is_tefuk,
        lnbts_actInterEnbDLCAggr_disabled,
        is_not_l2300,
        fewer_than_three_non_l2300_carriers_in_lnbts,
        is_flexi
    ], RULE_2A_LGCY),

    Rule(f'{CLASS_ABBR}.Rule_2B_LGCY', [
        is_tefuk,
        lnbts_actInterEnbDLCAggr_disabled,
        is_not_l2300,
        more_than_two_non_l2300_carriers_in_lnbts,
        is_flexi
    ], RULE_2B_LGCY),

    Rule(f'{CLASS_ABBR}.Rule_2A2_LGCY', [
        is_tefuk,
        lnbts_actInterEnbDLCAggr_disabled,
        is_l2300,
        is_flexi
    ], RULE_2A2_LGCY),

    Rule(f'{CLASS_ABBR}.Rule_2C_LGCY', [
        is_tefuk,
        lnbts_actInterEnbDLCAggr_enabled,
        is_not_l2300,
        two_non_l2300_carriers_in_csr,
        is_flexi
    ], RULE_2C_LGCY),

    Rule(f'{CLASS_ABBR}.Rule_2D_LGCY', [
        is_tefuk,
        lnbts_actInterEnbDLCAggr_enabled,
        is_not_l2300,
        three_non_l2300_carriers_in_csr,
        is_flexi
    ], RULE_2D_LGCY),

    Rule(f'{CLASS_ABBR}.Rule_2E_LGCY', [
        is_vfuk,
        lnbts_actInterEnbDLCAggr_disabled,
        fewer_than_three_vf_carriers_in_lnbts,
        is_flexi
    ], RULE_2E_LGCY),

    Rule(f'{CLASS_ABBR}.Rule_2F_LGCY', [
        is_vfuk,
        lnbts_actInterEnbDLCAggr_disabled,
        three_vf_carriers_in_lnbts,
        is_flexi], RULE_2F_LGCY),

    Rule(f'{CLASS_ABBR}.Rule_2G_LGCY', [
        is_vfuk,
        lnbts_actInterEnbDLCAggr_enabled,
        two_vf_fdd_carriers_in_csr,
        is_flexi
    ], RULE_2G_LGCY),

    Rule(f'{CLASS_ABBR}.Rule_2G_LGCY', [
        is_vfuk,
        lnbts_actInterEnbDLCAggr_enabled,
        three_vf_fdd_carriers_in_csr,
        is_flexi], RULE_2G_LGCY)
]

RULE_2_LGCY = RuleGroup(f'{CLASS_ABBR}.Rule_2_LGCY', RULES_2_LGCY)

################################################################################
# RULE 4
################################################################################
RULE_4A = [Action({'actCaBlocking': 0})]
RULE_4B = [Action({
    'actCaBlocking': 1,
    'loadBasedBlockThresholdblockNumRrcConn': 25,
    'loadBasedBlockThresholdblockThresholdGbrDl': 80,
    'loadBasedBlockThresholdblockThresholdNonGbrDl': 50,
    'loadBasedBlockThresholdblockThresholdPdcch': 70
})]

RULES_4 = [
    Rule(f'{CLASS_ABBR}.Rule_4A', [
        is_tefuk,
        one_tef_carrier_in_lnbts
    ], RULE_4A),
    Rule(f'{CLASS_ABBR}.Rule_4A', [
        is_tefuk,
        any_tdd_cells_in_node,
    ], RULE_4A),
    Rule(f'{CLASS_ABBR}.Rule_4B', [
        is_tefuk,
        more_than_one_tef_carrier_in_lnbts
    ], RULE_4B)
]

RULE_4 = RuleGroup(f'{CLASS_ABBR}.Rule_1', RULES_4)


################################################################################
# RULE 6
################################################################################
RULE_6A = [Action({})]
RULE_6B = [Action({
    'furtherPlmnIdL': {
        '0': {
            'acbFurtherPlmnProfileId': '',
            'acbFurtherPlmnProfileIdCatM': '',
            'autoRemovalAllowed': 0,
            'cellReserve': 0,
            'defDcnGroupId': '',
            'mcc': 234,
            'mnc': 15,
            'mncLength': 2,
            'upperLayerIndicationR15': ''
        }
    }
})]
RULE_6C = [Action({
    'furtherPlmnIdL': {
        '0': {
            'acbFurtherPlmnProfileId': '',
            'acbFurtherPlmnProfileIdCatM': '',
            'autoRemovalAllowed': 0,
            'cellReserve': 0,
            'defDcnGroupId': '',
            'mcc': 234,
            'mnc': 15,
            'mncLength': 2,
            'upperLayerIndicationR15': 1
        }
    }
})]

RULES_6 = [
    Rule(f'{CLASS_ABBR}.Rule_6A', [is_vfuk, only_vf_cells_in_lnbts], RULE_6A),

    Rule(f'{CLASS_ABBR}.Rule_6B', [
        is_vfuk,
        tef_cells_in_lnbts,
        no_co_sited_vf_nr5g
    ], RULE_6B),
    Rule(f'{CLASS_ABBR}.Rule_6B', [
        is_vfuk,
        tef_cells_in_lnbts,
        is_nbiot
    ], RULE_6B),

    Rule(f'{CLASS_ABBR}.Rule_6C', [
        is_vfuk,
        tef_cells_in_lnbts,
        co_sited_vf_nr5g
    ], RULE_6C)
]

RULE_6 = RuleGroup(f'{CLASS_ABBR}.Rule_6', RULES_6)


################################################################################
# RULE 8
################################################################################
RULE_8A = [Action({'pMax': 430})]
RULE_8B = [Action({'pMax': 230})]
RULE_8C = [Action({'pMax': 430})]
RULE_8D = [Action({'pMax': 418})]
RULE_8E = [Action({'pMax': 430})]
RULE_8F = [Action({'pMax': 418})]
RULE_8G = [Action({'pMax': 430})]
RULE_8H = [Action({'pMax': 373})]

RULES_8 = [
    Rule(f'{CLASS_ABBR}.Rule_8A', [is_not_l2300, is_macro_cell], RULE_8A),
    Rule(f'{CLASS_ABBR}.Rule_8B', [is_not_l2300,
                                   is_airscale, is_small_cell], RULE_8B),
    Rule(f'{CLASS_ABBR}.Rule_8C', [
        is_l2300,
        is_mimo_2x2,
        single_tdd_carrier_in_lnbts
    ], RULE_8C),
    Rule(f'{CLASS_ABBR}.Rule_8D', [
        is_l2300,
        is_mimo_2x2,
        dual_tdd_carrier_in_lnbts
    ], RULE_8D),
    Rule(f'{CLASS_ABBR}.Rule_8E', [
        is_l2300,
        is_mimo_4x4,
        single_tdd_carrier_in_lnbts
    ], RULE_8E),
    Rule(f'{CLASS_ABBR}.Rule_8F', [
        is_l2300,
        is_mimo_4x4,
        dual_tdd_carrier_in_lnbts
    ], RULE_8F),
    Rule(f'{CLASS_ABBR}.Rule_8G', [
        is_l2300,
        is_mimo_4x4,
        # TODO: is AZNC
    ], RULE_8G),
    Rule(f'{CLASS_ABBR}.Rule_8H', [
        is_l2300,
        is_mimo_8x8
    ], RULE_8H)
]

RULE_8 = RuleGroup(f'{CLASS_ABBR}.Rule_8', RULES_8)


################################################################################
# RULE 9
################################################################################
RULE_9A = [Action({'actDownSampling': 0})]
RULE_9B = [Action({'actDownSampling': 1})]

RULES_9 = [
    Rule(f'{CLASS_ABBR}.Rule_9A', [cpri_iq_compression_disabled], RULE_9A),
    Rule(f'{CLASS_ABBR}.Rule_9B', [cpri_iq_compression_enabled], RULE_9B)
]

RULE_9 = RuleGroup(f'{CLASS_ABBR}.Rule_9', RULES_9)


################################################################################
# RULE 12
################################################################################
RULE_12A = [Action({
    'actInactiveTimeForwarding': 0,
    'actTtibAcqi': 0,
    'actTtibRsc': 1,
    'actTtiBundling': 1,
    'cellTechnology': 0,
    'maxPeriodicCqiIncrease': 15,
    'msg3ConsecutiveDtx': 2,
    'ttibAltUlPrbThreshold': 0,
    'ttibMinDelayAfterBearerSetup': 5000,
    'ttibMinUlPrb': 3,
    'ttibSinrDwellTimeIn': 200,
    'ttibSinrDwellTimeOut': 200,
    'ttibUlsMaxPacketSeg': '',
    'ttibUlsMinTbs': 144,
    'ulScellConfigLevel': 10,
    'maxPdcchAggHighLoad': 16,
    'actPdcchQci1SrbControl': 0,
    'pdcchCqiOffsetQci1': 0,
    'maxPdcchCqiShiftQci1': '',
    'minPdcchCqiShiftQci1': '',
    'actVoipCovBoost': 0,
    'pdcchAlpha': 16
})]
RULE_12B = [Action({
    'actInactiveTimeForwarding': '',
    'actTtibAcqi': '',
    'actTtibRsc': '',
    'actTtiBundling': 0,
    'cellTechnology': 1,
    'maxPeriodicCqiIncrease': '',
    'msg3ConsecutiveDtx': 0,
    'ttibAltUlPrbThreshold': '',
    'ttibMinDelayAfterBearerSetup': '',
    'ttibMinUlPrb': '',
    'ttibSinrDwellTimeIn': '',
    'ttibSinrDwellTimeOut': '',
    'ttibUlsMaxPacketSeg': '',
    'ttibUlsMinTbs': '',
    'ulScellConfigLevel': 20,
    'maxPdcchAggHighLoad': 12,
    'actPdcchQci1SrbControl': 1,
    'pdcchCqiOffsetQci1': -20,
    'maxPdcchCqiShiftQci1': 100,
    'minPdcchCqiShiftQci1': -100,
    'actVoipCovBoost': 1,
    'pdcchAlpha': 18
})]

RULES_12 = [
    Rule(f'{CLASS_ABBR}.Rule_1A', [is_not_l2300], RULE_12A),
    Rule(f'{CLASS_ABBR}.Rule_1B', [is_l2300], RULE_12B)
]

RULE_12 = RuleGroup(f'{CLASS_ABBR}.Rule_1', RULES_12)


################################################################################
# RULE 10 # TODO: will need tuning....
################################################################################
RULE_10A = [Action({
    'actPeriodicB1NRMeas': 0,
    'actDrxDuringMeasGap': 0
})]
RULE_10B = [Action({
    'actPeriodicB1NRMeas': 2,
    'actDrxDuringMeasGap': 1
})]
RULE_10E = [Action({
    'actPeriodicB1NRMeas': 0,
    'actDrxDuringMeasGap': 0
})]
RULE_10C = [Action({
    'actPeriodicB1NRMeas': 0,
    'actDataSessionProf': 1,
    'actDrxDuringMeasGap': 0
})]
RULE_10D = [Action({
    'actPeriodicB1NRMeas': 2,
    'actDataSessionProf': 0,
    'actDrxDuringMeasGap': 1
})]

RULES_10 = [
    Rule(f'{CLASS_ABBR}.Rule_10A', [
        is_tefuk,
        no_cell_in_sector_has_5g_relationship
    ], RULE_10A),
    Rule(f'{CLASS_ABBR}.Rule_10B', [is_tefuk, co_sited_tef_nr5g], RULE_10B),
    Rule(f'{CLASS_ABBR}.Rule_10E', [is_tefuk, no_co_sited_tef_nr5g], RULE_10E),
    Rule(f'{CLASS_ABBR}.Rule_10C', [is_vfuk, no_co_sited_vf_nr5g], RULE_10C),
    Rule(f'{CLASS_ABBR}.Rule_10C', [is_vfuk, is_nbiot], RULE_10C),
    Rule(f'{CLASS_ABBR}.Rule_10D', [is_vfuk, co_sited_vf_nr5g], RULE_10D)
]

RULE_10 = RuleGroup(f'{CLASS_ABBR}.Rule_10', RULES_10)


################################################################################
# RULE 11
################################################################################
RULE_11A = [Action({'idleLBCellReSelPrioEnDc': ''})]
RULE_11F = [Action({'idleLBCellReSelPrioEnDc': 10})]
RULE_11G = [Action({'idleLBCellReSelPrioEnDc': 10})]
RULE_11M = [Action({'idleLBCellReSelPrioEnDc': 10})]
RULE_11H = [Action({'idleLBCellReSelPrioEnDc': 15})]
RULE_11I = [Action({'idleLBCellReSelPrioEnDc': 25})]
RULE_11N = [Action({'idleLBCellReSelPrioEnDc': 20})]
RULE_11J = [Action({'idleLBCellReSelPrioEnDc': 20})]
RULE_11K = [Action({'idleLBCellReSelPrioEnDc': 30})]

RULES_11 = [
    Rule(f'{CLASS_ABBR}.Rule_11A', [
        is_tefuk,
        no_cell_in_sector_has_5g_relationship
    ], RULE_11A),
    Rule(f'{CLASS_ABBR}.Rule_11F', [
        is_tefuk,
        any_cell_in_sector_has_5g_relationship,
        is_l2300_c1,
        single_tdd_carrier_in_lnbts
    ], RULE_11F),
    Rule(f'{CLASS_ABBR}.Rule_11G', [
        is_tefuk,
        any_cell_in_sector_has_5g_relationship,
        is_l2300_c1,
        dual_tdd_carrier_in_lnbts
    ], RULE_11G),
    Rule(f'{CLASS_ABBR}.Rule_11M', [
        is_tefuk,
        any_cell_in_sector_has_5g_relationship,
        is_l2300_c2
    ], RULE_11M),
    Rule(f'{CLASS_ABBR}.Rule_11H', [
        is_tefuk,
        any_cell_in_sector_has_5g_relationship,
        is_l1800
    ], RULE_11H),
    Rule(f'{CLASS_ABBR}.Rule_11I', [
        is_tefuk,
        any_cell_in_sector_has_5g_relationship,
        is_l800
    ], RULE_11I),
    Rule(f'{CLASS_ABBR}.Rule_11N', [
        is_tefuk,
        any_cell_in_sector_has_5g_relationship,
        is_l700
    ], RULE_11N),
    Rule(f'{CLASS_ABBR}.Rule_11J', [
        is_tefuk,
        any_cell_in_sector_has_5g_relationship,
        is_l900
    ], RULE_11J),
    Rule(f'{CLASS_ABBR}.Rule_11K', [
        is_tefuk,
        any_cell_in_sector_has_5g_relationship,
        is_l2100
    ], RULE_11K)
]

RULE_11 = RuleGroup(f'{CLASS_ABBR}.Rule_11', RULES_11)


################################################################################
# RULE 13 # TODO: need to map to HW!!
################################################################################
RULE_13A = [Action({
    'actMicroDtx': 1,
    'mdtxAggressiveness': 12,
    'mdtxPdcchSymb': 3
})]
RULE_13B = [Action({
    'actMicroDtx': 1,
    'mdtxAggressiveness': 2,
    'mdtxPdcchSymb': 3
})]
RULE_13C = [Action({
    'actMicroDtx': 0,
    'mdtxAggressiveness': '',
    'mdtxPdcchSymb': ''
})]

RULES_13 = [
    Rule(f'{CLASS_ABBR}.Rule_13A', [is_not_l2300], RULE_13A),
    Rule(f'{CLASS_ABBR}.Rule_13B', [is_not_l2300, is_false], RULE_13B),
    Rule(f'{CLASS_ABBR}.Rule_13C', [is_l2300], RULE_13C)
]

RULE_13 = RuleGroup(f'{CLASS_ABBR}.Rule_13', RULES_13)


################################################################################
# RULE 14
################################################################################
RULE_14A = [Action({'actAmle': 1})]
RULE_14B = [Action({'actAmle': 0})]

RULES_14 = [
    Rule(f'{CLASS_ABBR}.Rule_14A', [is_tefuk, is_l800], RULE_14A),
    Rule(f'{CLASS_ABBR}.Rule_14A', [is_tefuk, is_l2300], RULE_14A),
    Rule(f'{CLASS_ABBR}.Rule_14B', [is_tefuk, is_not_l800_or_l2300], RULE_14B)
]

RULE_14 = RuleGroup(f'{CLASS_ABBR}.Rule_14', RULES_14)


################################################################################
# RULE 16
################################################################################
RULE_16A = [Action({'expectedCellSize': 1})]
RULE_16B = [Action({'expectedCellSize': 3})]

RULES_16 = [
    Rule(f'{CLASS_ABBR}.Rule_16A', [is_rc3], RULE_16A),
    Rule(f'{CLASS_ABBR}.Rule_16B', [is_not_rc3], RULE_16B)
]

RULE_16 = RuleGroup(f'{CLASS_ABBR}.Rule_16', RULES_16)


################################################################################
# RULE 17 # TODO: decription is ambiguous - which set applies to which cell?
################################################################################
RULE_17A = [Action({
    'nbIotLinkedCellId': '',
    'nbIoTMode': 0
})]
RULE_17B = [Action({
    'nbIotLinkedCellId': [10, 20, 30],
    'nbIoTMode': 3
})]
RULE_17C = [Action({
    'nbIotLinkedCellId': [11, 21, 31],
    'nbIoTMode': 3
})]

RULES_17 = [
    Rule(f'{CLASS_ABBR}.Rule_17A', [is_vfuk, vf_nbiot_not_in_lnbts], RULE_17A),
    Rule(f'{CLASS_ABBR}.Rule_17B', [is_vfuk, is_nbiot], RULE_17B),
    Rule(f'{CLASS_ABBR}.Rule_17C', [
         is_vfuk, is_not_nbiot, vf_nbiot_in_lnbts], RULE_17C)
]

RULE_17 = RuleGroup(f'{CLASS_ABBR}.Rule_17', RULES_17)


################################################################################
# RULE 18
################################################################################
RULE_18A = [Action({'actAntPortMap': 1})]
RULE_18B = [Action({'actAntPortMap': 0})]

RULES_18 = [
    Rule(f'{CLASS_ABBR}.Rule_1A', [is_tefuk, is_mimo_4x4, is_l2300], RULE_18A),
    Rule(f'{CLASS_ABBR}.Rule_1A', [is_tefuk, is_mimo_4x4, is_l2100], RULE_18A),
    Rule(f'{CLASS_ABBR}.Rule_1B', [is_true], RULE_18B)
]

RULE_18 = RuleGroup(f'{CLASS_ABBR}.Rule_1', RULES_18)

################################################################################
# RULE 20
################################################################################
RULE_20A = [Action({'actExtSib1': 1, 'actReturnTo5GSA': 2})]
RULE_20B = [Action({'actExtSib1': 0, 'actReturnTo5GSA': 0})]

RULES_20 = [
    Rule(f'{CLASS_ABBR}.Rule_20A', [
        is_tefuk, 
        co_sited_nr5g_standalone
    ], RULE_20A),
    Rule(f'{CLASS_ABBR}.Rule_20B', [
        is_tefuk, 
        no_co_sited_nr5g_standalone
    ], RULE_20B)
]

RULE_20 = RuleGroup(f'{CLASS_ABBR}.Rule_20', RULES_20)


################################################################################
################################################################################

RULES = [
    RULE_1,
    RULE_1_EXTRA,
    RULE_19,
    RULE_2,
    RULE_2_LGCY,
    RULE_4,
    RULE_6,
    RULE_8,
    RULE_9,
    RULE_12,
    RULE_10,
    RULE_11,
    RULE_13,
    RULE_14,
    RULE_16,
    RULE_17,
    RULE_18,
    RULE_20
]

################################################################################
################################################################################


class RuleSetLNCEL(RuleSet):
    @property
    def rules(self):
        ########################################################################
        # RULE 5
        ########################################################################
        RULE_5x = [Action({'lcrId': self.data.cell_id})]

        RULES_5 = [
            Rule(f'{CLASS_ABBR}.Rule_5', [Condition('LcrId')], RULE_5x)
        ]

        RULE_5 = RuleGroup(f'{CLASS_ABBR}.Rule_1', RULES_5)

        return [RULE_5]

    def apply(self):
        fact = Fact(self.data)
        rules = copy.deepcopy(RULES)
        rules.extend(self.rules)

        instance_pars = self.run_rules(rules, fact)

        self.parameters.update(instance_pars)

        specific_pars = {
            'name': self.data.parameter_value('cell_name'),
            'administrativeState': 3,
            'cellName': self.data.parameter_value('cell_name'),
            'phyCellId': self.data.parameter_value('pci'),
            'tac': self.data.parameter_value('tac')
        }

        self.parameters.update(specific_pars)

        dn = self.copy_dn_mask()
        dn = dn.replace('${instance}', str(self.data.cell_id))
        self.result.append({
            'dn': dn,
            'data': self.parameters
        })
