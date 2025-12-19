import copy
import logging

from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import (Action, Condition,
                                                        Fact, Rule, RuleGroup)
from common.customers.tefuk.design.rules.engine.conditions import (
    all_tef_cells_in_single_node, all_vf_cells_in_single_node,
    any_cell_has_5g_anchor, both_operators_with_one_carrier_in_lnbts,
    co_sited_nr5g_standalone, fdd_and_tdd_in_single_logical_node,
    fdd_and_tdd_not_in_single_logical_node, fdd_or_tdd_with_nr5g, is_airscale,
    is_dss, is_flexi_f, is_not_dss, is_not_rc3, is_rc3, l700_fdd_in_csr,
    l700_fdd_not_in_csr, l900_co_sited, l900_not_co_sited, l2300_in_lnbts,
    l2300_not_in_lnbts, l2600_fdd_in_csr, l2600_fdd_not_in_csr,
    lnbts_actInterEnbDLCAggr_disabled, lnbts_rule_1b,
    more_than_one_carrier_per_operator, more_than_one_sector_in_lnbts,
    no_cell_has_5g_anchor, no_co_sited_nr5g_standalone,
    no_more_than_one_carrier_per_operator,
    no_more_than_one_tef_fdd_carrier_in_lnbts,
    no_more_than_one_tef_tdd_carrier_in_lnbts,
    no_more_than_one_vf_fdd_carrier_in_lnbts, no_tef_cells_in_lnbts,
    not_vf_backhaul, one_sector_in_lnbts, only_fdd_in_lnbts, only_tdd_in_lnbts,
    only_tef_cells_in_lnbts, single_earfcn_in_antenna_line, tdd_without_nr5g,
    tef_cells_in_lnbts, tef_l800_l900, tef_l800_l1800_not_l2100,
    tef_l2100_1tx_2tx_and_l800, tef_l2100_4tx_and_l800,
    tef_or_vf_cells_in_multiple_nodes, tef_two_carrier_tdd_1tx_2tx,
    tef_two_carrier_tdd_4tx, three_earfcn_in_antenna_line,
    two_earfcn_in_antenna_line, vf_backhaul, vf_cells_in_lnbts)

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'LNBTS'

################################################################################
# RULE 1
################################################################################
RULE_1A = [Action({
    'actDLCAggr': 0,
    'actAdvScellMeas': 0,
    'actPcellSwap': 0,
    'actFlexScellSelect': 0,
    'actULCAggr': 0,
    'actFlexCaMgmt': 0
})]
RULE_1B = [Action({
    'actDLCAggr': 1,
    'actAdvScellMeas': 1,
    'actPcellSwap': 1,
    'actFlexScellSelect': 1,
    'actULCAggr': 2,
    'actFlexCaMgmt': 1
})]
RULE_1C = [Action({
    'actDLCAggr': 0,
    'actAdvScellMeas': 0,
    'actPcellSwap': 0,
    'actFlexScellSelect': 0,
    'actULCAggr': 0,
    'actFlexCaMgmt': 0
})]
RULE_1D = [Action({
    'actDLCAggr': 1,
    'actAdvScellMeas': 1,
    'actPcellSwap': 1,
    'actFlexScellSelect': 1,
    'actULCAggr': 2,
    'actFlexCaMgmt': 1
})]

RULES_1 = [
    Rule(f'{CLASS_ABBR}.Rule_1A', [
        fdd_and_tdd_not_in_single_logical_node,
        both_operators_with_one_carrier_in_lnbts,
        lnbts_actInterEnbDLCAggr_disabled
    ], RULE_1A),

    Rule(f'{CLASS_ABBR}.Rule_1B', [
         fdd_and_tdd_not_in_single_logical_node,
         lnbts_rule_1b
         ], RULE_1B),

    Rule(f'{CLASS_ABBR}.Rule_1C', [
        fdd_and_tdd_in_single_logical_node,
        no_more_than_one_tef_fdd_carrier_in_lnbts,
        no_more_than_one_tef_tdd_carrier_in_lnbts,
        no_more_than_one_vf_fdd_carrier_in_lnbts,
        is_airscale
    ], RULE_1C),

    Rule(f'{CLASS_ABBR}.Rule_1D', [
        fdd_and_tdd_in_single_logical_node,
        is_airscale
    ], RULE_1D)
]

RULE_1 = RuleGroup(f'{CLASS_ABBR}.Rule_1', RULES_1)

################################################################################
# RULE 2
################################################################################
RULE_2A = [Action({'actMultipleCarrier': 1})]
RULE_2B = [Action({'actMultipleCarrier': 2})]
RULE_2C = [Action({'actMultipleCarrier': 3})]

RULES_2 = [
    Rule(f'{CLASS_ABBR}.Rule_2A', [single_earfcn_in_antenna_line], RULE_2A),
    Rule(f'{CLASS_ABBR}.Rule_2B', [two_earfcn_in_antenna_line], RULE_2B),
    Rule(f'{CLASS_ABBR}.Rule_2C', [three_earfcn_in_antenna_line], RULE_2C)
]

RULE_2 = RuleGroup(f'{CLASS_ABBR}.Rule_2', RULES_2)

################################################################################
# RULE 3
################################################################################
RULE_3A = [Action({'actRtPerfMonitoring': 0})]
RULE_3B = [Action({'actRtPerfMonitoring': 1})]

RULES_3 = [
    Rule(f'{CLASS_ABBR}.Rule_3A', [is_not_rc3], RULE_3A),
    Rule(f'{CLASS_ABBR}.Rule_3B', [is_rc3], RULE_3B)
]

RULE_3 = RuleGroup(f'{CLASS_ABBR}.Rule_3', RULES_3)

################################################################################
# RULE 6
################################################################################
RULE_6A = [Action({'mnc': 10})]
RULE_6B = [Action({'mnc': 15})]

RULES_6 = [
    Rule(f'{CLASS_ABBR}.Rule_6A', [tef_cells_in_lnbts], RULE_6A),
    Rule(f'{CLASS_ABBR}.Rule_6B', [no_tef_cells_in_lnbts], RULE_6B)
]

RULE_6 = RuleGroup(f'{CLASS_ABBR}.Rule_6', RULES_6)

################################################################################
# RULE 8
################################################################################
RULE_8A = [Action({'actTransportSeparationLte': 0, 'actDCN': 0})]
RULE_8B = [Action({'actTransportSeparationLte': 1, 'actDCN': 1})]

RULES_8 = [
    Rule(f'{CLASS_ABBR}.Rule_8A', [only_tef_cells_in_lnbts], RULE_8A),
    Rule(f'{CLASS_ABBR}.Rule_8B', [vf_cells_in_lnbts], RULE_8B)
]

RULE_8 = RuleGroup(f'{CLASS_ABBR}.Rule_8', RULES_8)

################################################################################
# RULE 9
################################################################################
RULE_9A = [Action({'cPlaneDscp': '26'})]
RULE_9B = [Action({'cPlaneDscp': '34'})]

RULES_9 = [
    Rule(f'{CLASS_ABBR}.Rule_9A', [vf_backhaul], RULE_9A),
    Rule(f'{CLASS_ABBR}.Rule_9B', [not_vf_backhaul], RULE_9B)
]

RULE_9 = RuleGroup(f'{CLASS_ABBR}.Rule_9', RULES_9)

################################################################################
# RULE 11
################################################################################
RULE_11A = [Action({
    'actCAggrLteNrDualConnectivity': 0,
    'actDynTrigLteNrDualConnectivity': 0,
    'actLteNrDualConnectivity': 0,
    'actVoLteNoEnDc': 0,
    'actHoWoSnChg': 0,
    'actEndcDropMonitor': 0,
    'actEnDcLteDlMimoOptBcSel': 0,
    'actEnDcNrFeatSetIdBcSel': 0,
    'actEnhFlexCaWithEnDc': 0,
    'actRCREnDc': 0,
    'enableBwComSetChkEnDc': 0,
    'actULCaForEnDc': 0,
    'actSnChangeSnInit': 0,
    'enableNonCompBcsChkEnDc': 0,
    'actUeTrigEnDcTakeBack': 0,
    'actUL256QamForEnDc': 0,
    'actIdleLBEnDcAware': 0,
    'actMeasGapIfEnDc': 0,
    'actMeasGapCoordEnDc': 0,
    'actDrxCoordEnDc': 0,
    'tS1eRABModInd': '',
    'actB1ExtMeasNR': 0
})]
RULE_11C = [Action({
    'actCAggrLteNrDualConnectivity': 0,
    'actDynTrigLteNrDualConnectivity': 1,
    'actLteNrDualConnectivity': 1,
    'actVoLteNoEnDc': 3,
    'actHoWoSnChg': 3,
    'actEndcDropMonitor': 1,
    'actEnDcLteDlMimoOptBcSel': 0,
    'actEnDcNrFeatSetIdBcSel': 0,
    'actEnhFlexCaWithEnDc': 0,
    'actRCREnDc': 1,
    'enableBwComSetChkEnDc': 0,
    'actULCaForEnDc': 0,
    'actSnChangeSnInit': 1,
    'enableNonCompBcsChkEnDc': 0,
    'actUeTrigEnDcTakeBack': 2,
    'actUL256QamForEnDc': 0,
    'actIdleLBEnDcAware': 1,
    'actMeasGapIfEnDc': 1,
    'actMeasGapCoordEnDc': 2,
    'actDrxCoordEnDc': 2,
    'tS1eRABModInd': 2000,
    'actB1ExtMeasNR': 1
})]
RULE_11D = [Action({
    'actCAggrLteNrDualConnectivity': 2,
    'actDynTrigLteNrDualConnectivity': 1,
    'actLteNrDualConnectivity': 1,
    'actVoLteNoEnDc': 3,
    'actHoWoSnChg': 3,
    'actEndcDropMonitor': 1,
    'actEnDcLteDlMimoOptBcSel': 1,
    'actEnDcNrFeatSetIdBcSel': 1,
    'actEnhFlexCaWithEnDc': 1,
    'actRCREnDc': 1,
    'enableBwComSetChkEnDc': 1,
    'actULCaForEnDc': 1,
    'actSnChangeSnInit': 1,
    'enableNonCompBcsChkEnDc': 1,
    'actUeTrigEnDcTakeBack': 2,
    'actUL256QamForEnDc': 2,
    'actIdleLBEnDcAware': 1,
    'actMeasGapIfEnDc': 1,
    'actMeasGapCoordEnDc': 2,
    'actDrxCoordEnDc': 2,
    'tS1eRABModInd': 2000,
    'actB1ExtMeasNR': 1
})]
RULE_11I = [Action({
    'actCAggrLteNrDualConnectivity': 0,
    'actDynTrigLteNrDualConnectivity': 0,
    'actLteNrDualConnectivity': 1,
    'actVoLteNoEnDc': 3,
    'actHoWoSnChg': 3,
    'actEndcDropMonitor': 0,
    'actEnDcLteDlMimoOptBcSel': 0,
    'actEnDcNrFeatSetIdBcSel': 0,
    'actEnhFlexCaWithEnDc': 0,
    'actRCREnDc': 1,
    'enableBwComSetChkEnDc': 0,
    'actULCaForEnDc': 0,
    'actSnChangeSnInit': 1,
    'enableNonCompBcsChkEnDc': 0,
    'actUeTrigEnDcTakeBack': 0,
    'actUL256QamForEnDc': 0,
    'actIdleLBEnDcAware': 1,
    'actMeasGapIfEnDc': 0,
    'actMeasGapCoordEnDc': 0,
    'actDrxCoordEnDc': 0,
    'tS1eRABModInd': 2000,
    'actB1ExtMeasNR': 0
})]
RULE_11J = RULE_11D
RULE_11J_ALT = RULE_11I
RULE_11B = RULE_11I

RULES_11 = [
    Rule(f'{CLASS_ABBR}.Rule_11A', [
        no_cell_has_5g_anchor
    ], RULE_11A),

    Rule(f'{CLASS_ABBR}.Rule_11C', [
        any_cell_has_5g_anchor,
        fdd_and_tdd_not_in_single_logical_node,
        fdd_or_tdd_with_nr5g,
        no_more_than_one_carrier_per_operator
    ], RULE_11C),

    Rule(f'{CLASS_ABBR}.Rule_11D', [
        any_cell_has_5g_anchor,
        fdd_and_tdd_not_in_single_logical_node,
        fdd_or_tdd_with_nr5g,
        more_than_one_carrier_per_operator
    ], RULE_11D),

    Rule(f'{CLASS_ABBR}.Rule_11I', [
        any_cell_has_5g_anchor,
        fdd_and_tdd_not_in_single_logical_node,
        tdd_without_nr5g
    ], RULE_11I),

    Rule(f'{CLASS_ABBR}.Rule_11J', [
        any_cell_has_5g_anchor,
        fdd_and_tdd_in_single_logical_node
    ], RULE_11J),

    Rule(f'{CLASS_ABBR}.Rule_11J_ALT', [
        any_cell_has_5g_anchor,
        fdd_and_tdd_in_single_logical_node
    ], RULE_11J_ALT),

    Rule(f'{CLASS_ABBR}.Rule_11B', [
        Condition('Is False', fn=lambda item, *args: False)
    ], RULE_11B)
]

RULE_11 = RuleGroup(f'{CLASS_ABBR}.Rule_11', RULES_11)

################################################################################
# RULE 13
################################################################################
RULE_13A = [Action({'actCoMp': 0})]
RULE_13B = [Action({'actCoMp': 1})]

RULES_13 = [
    Rule(f'{CLASS_ABBR}.Rule_13A', [one_sector_in_lnbts], RULE_13A),
    Rule(f'{CLASS_ABBR}.Rule_13B', [more_than_one_sector_in_lnbts], RULE_13B)
]

RULE_13 = RuleGroup(f'{CLASS_ABBR}.Rule_13', RULES_13)

################################################################################
# RULE 12
################################################################################
RULE_12A = [Action({
    'actRsrqInterRatMobility': 1,
    'supportedCellTechnology': 0,
    'actUlTraffDrivUlCa': 1
})]
RULE_12B = [Action({
    'actRsrqInterRatMobility': 0,
    'supportedCellTechnology': 1,
    'actUlTraffDrivUlCa': 0
})]
RULE_12C = [Action({
    'actRsrqInterRatMobility': 1,
    'supportedCellTechnology': 2,
    'actUlTraffDrivUlCa': 1
})]

RULES_12 = [
    Rule(f'{CLASS_ABBR}.Rule_12A', [
        fdd_and_tdd_not_in_single_logical_node,
        l2300_not_in_lnbts
    ], RULE_12A),
    Rule(f'{CLASS_ABBR}.Rule_12B', [
        fdd_and_tdd_not_in_single_logical_node,
        l2300_in_lnbts
    ], RULE_12B),
    Rule(f'{CLASS_ABBR}.Rule_12C', [
        fdd_and_tdd_in_single_logical_node,
        is_airscale
    ], RULE_12C)
]

RULE_12 = RuleGroup(f'{CLASS_ABBR}.Rule_12', RULES_12)

################################################################################
# RULE 14
################################################################################
RULE_14A = [Action({'actExtMeasCtrl': 0})]
RULE_14B = [Action({'actExtMeasCtrl': 1})]

RULES_14 = [
    Rule(f'{CLASS_ABBR}.Rule_14A', [l900_not_co_sited], RULE_14A),
    Rule(f'{CLASS_ABBR}.Rule_14B', [l900_co_sited], RULE_14B)
]

RULE_14 = RuleGroup(f'{CLASS_ABBR}.Rule_14', RULES_14)

################################################################################
# RULE 10
################################################################################
RULE_10A = [Action({
    'qciTab1dscp': 46,
    'qciTab2dscp': 26,
    'qciTab3dscp': 36,
    'qciTab4dscp': 28,
    'qciTab5dscp': 34,
    'qciTab6dscp': 12,
    'qciTab7dscp': 22,
    'qciTab8dscp': 0,
    'qciTab9dscp': 14
})]
RULE_10B = [Action({
    'qciTab1dscp': 46,
    'qciTab2dscp': 38,
    'qciTab3dscp': 36,
    'qciTab4dscp': 34,
    'qciTab5dscp': 26,
    'qciTab6dscp': 28,
    'qciTab7dscp': 18,
    'qciTab8dscp': 10,
    'qciTab9dscp': 0
})]

RULES_10 = [
    Rule(f'{CLASS_ABBR}.Rule_10A', [not_vf_backhaul], RULE_10A),
    Rule(f'{CLASS_ABBR}.Rule_10B', [vf_backhaul], RULE_10B)
]

RULE_10 = RuleGroup(f'{CLASS_ABBR}.Rule_10', RULES_10)

################################################################################
# RULE 15
################################################################################
RULE_15A = [Action({
    'actLBPowerSaving': 1,
    'actLBRTXPowerSaving': 1,
    'actOnlineTXSwitch': 1
})]
RULE_15B = [Action({
    'actLBPowerSaving': 1,
    'actLBRTXPowerSaving': 0,
    'actOnlineTXSwitch': 0
})]
RULE_15C = [Action({
    'actLBPowerSaving': 1,
    'actLBRTXPowerSaving': 0,
    'actOnlineTXSwitch': 0
})]
RULE_15D = [Action({
    'actLBPowerSaving': 1,
    'actLBRTXPowerSaving': 0,
    'actOnlineTXSwitch': 0,
})]
RULE_15E = [Action({
    'actLBPowerSaving': 0,
    'actLBRTXPowerSaving': 0,
    'actOnlineTXSwitch': 0
})]
RULE_15F = [Action({
    'actLBPowerSaving': 0,
    'actLBRTXPowerSaving': 1,
    'actOnlineTXSwitch': 1
})]
RULE_15G = [Action({
    'actLBPowerSaving': 0,
    'actLBRTXPowerSaving': 0,
    'actOnlineTXSwitch': 0
})]
RULE_15H = [Action({
    'actLBPowerSaving': 1,
    'actLBRTXPowerSaving': 1,
    'actOnlineTXSwitch': 1
})]

RULES_15 = [
    Rule(f'{CLASS_ABBR}.Rule_15A', [
        fdd_and_tdd_not_in_single_logical_node,
        tef_l2100_4tx_and_l800
    ], RULE_15A),

    Rule(f'{CLASS_ABBR}.Rule_15B', [
        fdd_and_tdd_not_in_single_logical_node,
        tef_l2100_1tx_2tx_and_l800
    ], RULE_15B),

    Rule(f'{CLASS_ABBR}.Rule_15C', [
        fdd_and_tdd_not_in_single_logical_node,
        tef_l800_l1800_not_l2100
    ], RULE_15C),

    Rule(f'{CLASS_ABBR}.Rule_15D', [
        fdd_and_tdd_not_in_single_logical_node,
        tef_l800_l900
    ], RULE_15D),

    Rule(f'{CLASS_ABBR}.Rule_15F', [
        fdd_and_tdd_not_in_single_logical_node,
        tef_two_carrier_tdd_4tx
    ], RULE_15F),

    Rule(f'{CLASS_ABBR}.Rule_15G', [
        fdd_and_tdd_not_in_single_logical_node,
        tef_two_carrier_tdd_1tx_2tx
    ], RULE_15G),

    Rule(f'{CLASS_ABBR}.Rule_15H', [
        fdd_and_tdd_in_single_logical_node
    ], RULE_15H),

    Rule(f'{CLASS_ABBR}.Rule_15E', [Condition('Default Rule 15')], RULE_15E)
]

RULE_15 = RuleGroup(f'{CLASS_ABBR}.Rule_15', RULES_15)

################################################################################
# RULE 16
################################################################################
RULE_16A = [Action({
    'reqFreqBands': {
        '0': {
            'bandNumber': 20,
            'bandPrio': 1
        },
        '1': {
            'bandNumber': 8,
            'bandPrio': 4
        },
        '2': {
            'bandNumber': 3,
            'bandPrio': 3
        },
        '3': {
            'bandNumber': 1,
            'bandPrio': 2
        },
        '4': {
            'bandNumber': 40,
            'bandPrio': 5
        },
        '5': {
            'bandNumber': 28,
            'bandPrio': 6
        }
    }
})]
RULE_16B = [Action({
    'reqFreqBands': {
        '0': {
            'bandNumber': 20,
            'bandPrio': 1
        },
        '1': {
            'bandNumber': 8,
            'bandPrio': 4
        },
        '2': {
            'bandNumber': 3,
            'bandPrio': 3
        },
        '3': {
            'bandNumber': 1,
            'bandPrio': 2
        },
        '4': {
            'bandNumber': 40,
            'bandPrio': 5
        },
        '5': {
            'bandNumber': 7,
            'bandPrio': 6
        }
    }
})]
RULE_16C = [Action({
    'reqFreqBands': {
        '0': {
            'bandNumber': 20,
            'bandPrio': 1
        },
        '1': {
            'bandNumber': 8,
            'bandPrio': 4
        },
        '2': {
            'bandNumber': 3,
            'bandPrio': 3
        },
        '3': {
            'bandNumber': 1,
            'bandPrio': 2
        },
        '4': {
            'bandNumber': 40,
            'bandPrio': 5
        }
    }
})]
RULE_16D = [Action({
    'reqFreqBands': {
        '0': {
            'bandNumber': 20,
            'bandPrio': 1
        },
        '1': {
            'bandNumber': 8,
            'bandPrio': 4
        },
        '2': {
            'bandNumber': 3,
            'bandPrio': 3
        },
        '3': {
            'bandNumber': 1,
            'bandPrio': 2
        },
        '4': {
            'bandNumber': 40,
            'bandPrio': 5
        },
        '5': {
            'bandNumber': 7,
            'bandPrio': 6
        },
        '6': {
            'bandNumber': 28,
            'bandPrio': 7
        }
    }
})]

RULES_16 = [
    Rule(f'{CLASS_ABBR}.Rule_16E', [
        l700_fdd_in_csr,
        l2600_fdd_not_in_csr
    ], RULE_16A),

    Rule(f'{CLASS_ABBR}.Rule_16B', [
        l2600_fdd_in_csr,
        l700_fdd_not_in_csr
    ], RULE_16B),

    Rule(f'{CLASS_ABBR}.Rule_16C', [
        l2600_fdd_not_in_csr,
        l700_fdd_not_in_csr
    ], RULE_16C),

    Rule(f'{CLASS_ABBR}.Rule_16D', [
        l2600_fdd_in_csr,
        l700_fdd_in_csr
    ], RULE_16D)
]

RULE_16 = RuleGroup(f'{CLASS_ABBR}.Rule_16', RULES_16)


################################################################################
# RULE 17
################################################################################
RULE_17A = [Action({'actLteNrDss': 1})]
RULE_17B = [Action({'actLteNrDss': 0})]


RULES_17 = [
    Rule(f'{CLASS_ABBR}.Rule_17A', [is_dss], RULE_17A),
    Rule(f'{CLASS_ABBR}.Rule_17B', [is_not_dss], RULE_17B)
]

RULE_17 = RuleGroup(f'{CLASS_ABBR}.Rule_17', RULES_17)

################################################################################
# RULE 18
################################################################################
RULE_18A = [Action({
    'actUeBasedAnrNr': 0,
    'actLteNrFastNbrRelAdd': 0,
    'actEndcAutoX2Setup': 0
})]
RULE_18B = [Action({
    'actUeBasedAnrNr': 1,
    'actLteNrFastNbrRelAdd': 1,
    'actEndcAutoX2Setup': 1
})]
RULE_18C = [Action({
    'actUeBasedAnrNr': 0,
    'actLteNrFastNbrRelAdd': 0,
    'actEndcAutoX2Setup': 0
})]
RULE_18D = [Action({
    'actUeBasedAnrNr': 1,
    'actLteNrFastNbrRelAdd': 1,
    'actEndcAutoX2Setup': 1
})]

RULES_18 = [
    Rule(f'{CLASS_ABBR}.Rule_18A', [
        no_cell_has_5g_anchor
    ], RULE_18A),
    Rule(f'{CLASS_ABBR}.Rule_18B', [
        any_cell_has_5g_anchor,
        fdd_and_tdd_not_in_single_logical_node,
        only_fdd_in_lnbts
    ], RULE_18B),
    Rule(f'{CLASS_ABBR}.Rule_18C', [
        any_cell_has_5g_anchor,
        fdd_and_tdd_not_in_single_logical_node,
        only_tdd_in_lnbts
    ], RULE_18C),
    Rule(f'{CLASS_ABBR}.Rule_18D', [
        any_cell_has_5g_anchor,
        fdd_and_tdd_in_single_logical_node
    ], RULE_18D)
]

RULE_18 = RuleGroup(f'{CLASS_ABBR}.Rule_18', RULES_18)

################################################################################
# RULE 12X  (duplicate use of RULE 12 in workbook !!!)
################################################################################
RULE_12XA = [Action({
    'actAdvUlScellHandling': 0,
    'ulCaPathlossThr': 120
})]
RULE_12XB = [Action({
    'actAdvUlScellHandling': 1,
    'ulCaPathlossThr': 118
})]
RULE_12XC = [Action({
    'actAdvUlScellHandling': 0,
    'ulCaPathlossThr': 120
})]

RULES_12X = [
    Rule(f'{CLASS_ABBR}.Rule_12XA', [
         fdd_and_tdd_not_in_single_logical_node,
         l2300_not_in_lnbts
         ], RULE_12XA),
    Rule(f'{CLASS_ABBR}.Rule_12XB', [
        fdd_and_tdd_not_in_single_logical_node,
        l2300_in_lnbts
    ], RULE_12XB),
    Rule(f'{CLASS_ABBR}.Rule_12XC', [
        fdd_and_tdd_in_single_logical_node
    ], RULE_12XC)
]

RULE_12X = RuleGroup(f'{CLASS_ABBR}.Rule_12X', RULES_12X)

################################################################################
# RULE 19
################################################################################
RULE_19A = [Action({
    'imsEmerPlmnConfig': {
        '0': {
            'emerSessArpPreemCap': 1,
            'emerSessArpPreemVul': 0,
            'emerSessArpPrioLev': 1,
            'emerSessLimServ': 0,
            'emerSessMcc': 234,
            'emerSessMnc': 10,
            'emerSessMncLen': 2
        }
    }
})]
RULE_19B = [Action({
    'imsEmerPlmnConfig': {
        '0': {
            'emerSessArpPreemCap': 1,
            'emerSessArpPreemVul': 0,
            'emerSessArpPrioLev': 1,
            'emerSessLimServ': 0,
            'emerSessMcc': 234,
            'emerSessMnc': 10,
            'emerSessMncLen': 2
        },
        '1': {
            'emerSessArpPreemCap': 1,
            'emerSessArpPreemVul': 0,
            'emerSessArpPrioLev': 1,
            'emerSessLimServ': 0,
            'emerSessMcc': 234,
            'emerSessMnc': 15,
            'emerSessMncLen': 2
        }
    }
})]

RULES_19 = [
    Rule(f'{CLASS_ABBR}.Rule_19A', [
        only_tef_cells_in_lnbts
    ], RULE_19A),
    Rule(f'{CLASS_ABBR}.Rule_19B', [
        tef_cells_in_lnbts,
        vf_cells_in_lnbts
    ], RULE_19B)
]

RULE_19 = RuleGroup(f'{CLASS_ABBR}.Rule_19', RULES_19)

################################################################################
# RULE 20
################################################################################
RULE_20A = [Action({'actSIB24': 1})]
RULE_20B = [Action({'actSIB24': 0})]

RULES_20 = [
    Rule(f'{CLASS_ABBR}.Rule_20A', [
        tef_cells_in_lnbts, 
        co_sited_nr5g_standalone
    ], RULE_20A),
    Rule(f'{CLASS_ABBR}.Rule_20B', [
        tef_cells_in_lnbts, 
        no_co_sited_nr5g_standalone
    ], RULE_20B)
]

RULE_20 = RuleGroup(f'{CLASS_ABBR}.Rule_20', RULES_20)

################################################################################
################################################################################

RULES = [
    RULE_1,
    RULE_2,
    RULE_3,
    RULE_6,
    # RULE_7 needs dynamic content: in @property rules,
    RULE_8,
    RULE_9,
    RULE_11,
    RULE_13,
    RULE_12,
    RULE_14,
    RULE_10,
    RULE_15,
    RULE_16,
    RULE_17,
    RULE_12X,
    RULE_19,
    RULE_20
]

################################################################################
################################################################################


class RuleSetLNBTS(RuleSet):

    @ property
    def rules(self):
        ########################################################################
        # RULE 7
        ########################################################################
        caClusterMemberId = 2 if self.data.is_l800 else 3
        caClusterId = int(str(self.data.co_loc_site_id)[
                          1:]) if self.data.co_loc_site_id is not None else -1
        RULE_7B = [Action({
            'actInterEnbDLCAggr': 0,
            'caClusterId': '',
            'caClusterMemberId': ''
        })]
        RULE_7C = [Action({
            'actInterEnbDLCAggr': 0,
            'caClusterId': '',
            'caClusterMemberId': ''
        })]
        RULE_7D = [Action({
            'actInterEnbDLCAggr': 1,
            'caClusterId': caClusterId,
            'caClusterMemberId': caClusterMemberId
        })]

        RULES_7 = [
            Rule(f'{CLASS_ABBR}.Rule_7B', [
                is_flexi_f,
                l2300_in_lnbts
            ], RULE_7B),

            Rule(f'{CLASS_ABBR}.Rule_7C', [
                is_flexi_f,
                l2300_not_in_lnbts,
                all_tef_cells_in_single_node,
                all_vf_cells_in_single_node
            ], RULE_7C),

            Rule(f'{CLASS_ABBR}.Rule_7D', [
                is_flexi_f,
                l2300_not_in_lnbts,
                tef_or_vf_cells_in_multiple_nodes
            ], RULE_7D)
        ]

        RULE_7 = RuleGroup(f'{CLASS_ABBR}.Rule_7', RULES_7)

        return [
            RULE_7
        ]

    def apply(self):
        fact = Fact(self.data)
        rules = copy.deepcopy(RULES)
        rules.extend(self.rules)

        instance_pars = self.run_rules(rules, fact)

        self.parameters.update(instance_pars)

        specific_pars = {
            'name': self.data.parameter_value('enbname'),
            'enbName': self.data.parameter_value('enbname'),
        }

        self.parameters.update(specific_pars)

        dn = self.copy_dn_mask()
        dn = dn.replace('${instance}', str(self.data.site_id))
        self.result.append({
            'dn': dn,
            'data': self.parameters
        })
