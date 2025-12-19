import copy
import logging

import common.customers.tefuk.constants as constants
import common.vendors.nokia.netact as netact
from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import (Action, Condition,
                                                        Fact, Rule, RuleGroup)
from common.customers.tefuk.design.rules.engine.conditions import (
    instance_condition, is_l800, is_l900, is_l1800, is_l2100, is_l2100_10mhz,
    is_l2300, is_l2600, is_not_l1800, is_not_l2100_10mhz, is_not_l2300,
    is_not_rc3, is_rc3, is_tefuk, is_vfuk, l900_co_sited, l900_not_co_sited)

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'LNHOIF'


def create_instance_o(fact, *args):
    item = args[2]
    return all([
        item.is_tefuk,
        not item.is_l700,
        item.has_layer(constants.LAYER_TEF_L7)
    ])


def create_instance_a(fact, *args):
    item = args[2]
    return all([
        item.is_tefuk,
        not item.is_l800
    ])


def create_instance_b(fact, *args):
    item = args[2]
    return all([
        item.is_tefuk,
        not item.is_l900,
        item.has_layer(constants.LAYER_TEF_L9)
    ])


def create_instance_c(fact, *args):
    item = args[2]
    return all([
        item.is_tefuk,
        not item.is_l1800,
        item.has_layer(constants.LAYER_TEF_L18)
    ])


def create_instance_d(fact, *args):
    item = args[2]
    return all([
        item.is_tefuk,
        not item.is_l2100_10mhz,
        item.has_layer(constants.LAYER_TEF_L21)
    ])


def create_instance_f(fact, *args):
    item = args[2]
    return all([
        item.is_tefuk,
        not item.is_l2300_c1,
        item.has_layer(constants.LAYER_TEF_L23TD1)
    ])


def create_instance_g(fact, *args):
    item = args[2]
    return all([
        item.is_tefuk,
        not item.is_l2300_c2,
        item.has_layer(constants.LAYER_TEF_L23TD2)
    ])


def create_instance_h(fact, *args):
    item = args[2]
    return all([
        item.is_tefuk,
        any([
            item.is_l2100,
            item.is_l2300
        ])
    ])


def create_instance_p(fact, *args):
    item = args[2]
    return all([
        item.is_tefuk,
        not item.is_l2600,
        item.has_layer(constants.LAYER_TEF_L26TD)
    ])


def create_instance_i(fact, *args):
    item = args[2]
    return all([
        item.is_vfuk,
        not item.is_l800,
        not item.is_nbiot
    ])


def create_instance_j(fact, *args):
    item = args[2]
    return all([
        item.is_vfuk,
        not item.is_l900,
        item.has_layer(constants.LAYER_TEF_L9),
        not item.is_nbiot
    ])


def create_instance_k(fact, *args):
    item = args[2]
    return all([
        item.is_vfuk,
        not item.is_l1800,
        item.has_layer(constants.LAYER_TEF_L18),
        not item.is_nbiot
    ])


def create_instance_l(fact, *args):
    item = args[2]
    return all([
        item.is_vfuk,
        any([
            all([
                not item.is_l2100_10mhz,
                item.has_layer(constants.LAYER_TEF_L21)
            ]),
            item.is_l800
        ]),
        not item.is_nbiot
    ])


def create_instance_m(fact, *args):
    item = args[2]
    return all([
        item.is_vfuk,
        any([
            all([
                not item.is_l2100_15mhz,
                item.has_layer(constants.LAYER_TEF_L21)
            ]),
            item.is_l800
        ]),
        not item.is_nbiot
    ])


def create_instance_n(fact, *args):
    item = args[2]
    return all([
        item.is_vfuk,
        any([
            all([
                not item.is_l2600,
                item.has_layer(constants.LAYER_TEF_L26TD)
            ]),
            item.is_l800
        ]),
        not item.is_nbiot
    ])


################################################################################
# INSTANCE RULES
################################################################################
RULE_1O_DEFAULT = {
    '${instance}': 9,
    'eutraCarrierInfo': 9260,
    'measurementBandwidth': 3,
    'a3ReportIntervalRsrpInterFreq': 1,
    'a3ReportIntervalRsrqInterFreq': 1,
    'a3TimeToTriggerRsrqInterFreq': 8
}
RULE_1O_L18 = {
    '${instance}': 9,
    'eutraCarrierInfo': 9260,
    'measurementBandwidth': 3,
    'a3ReportIntervalRsrpInterFreq': 1,
    'a3ReportIntervalRsrqInterFreq': 1,
    'a3TimeToTriggerRsrqInterFreq': 8
}
RULE_1O_L21 = {
    '${instance}': 9,
    'eutraCarrierInfo': 9260,
    'measurementBandwidth': 3,
    'a3ReportIntervalRsrpInterFreq': 1,
    'a3ReportIntervalRsrqInterFreq': 0,
    'a3TimeToTriggerRsrqInterFreq': 7
}
RULE_1O_L23 = {
    '${instance}': 9,
    'eutraCarrierInfo': 9260,
    'measurementBandwidth': 3,
    'a3ReportIntervalRsrpInterFreq': 0,
    'a3ReportIntervalRsrqInterFreq': '',
    'a3TimeToTriggerRsrqInterFreq': ''
}

RULE_1A_DEFAULT = {
    '${instance}': 1,
    'eutraCarrierInfo': 6400,
    'measurementBandwidth': 3,
    'a3ReportIntervalRsrpInterFreq': 1,
    'a3ReportIntervalRsrqInterFreq': 1,
    'a3TimeToTriggerRsrqInterFreq': 8
}
RULE_1A_L18 = {
    '${instance}': 1,
    'eutraCarrierInfo': 6400,
    'measurementBandwidth': 3,
    'a3ReportIntervalRsrpInterFreq': 0,
    'a3ReportIntervalRsrqInterFreq': 1,
    'a3TimeToTriggerRsrqInterFreq': 8
}
RULE_1A_L21 = {
    '${instance}': 1,
    'eutraCarrierInfo': 6400,
    'measurementBandwidth': 3,
    'a3ReportIntervalRsrpInterFreq': 0,
    'a3ReportIntervalRsrqInterFreq': 0,
    'a3TimeToTriggerRsrqInterFreq': 7
}
RULE_1A_L23 = {
    '${instance}': 1,
    'eutraCarrierInfo': 6400,
    'measurementBandwidth': 3,
    'a3ReportIntervalRsrpInterFreq': 0,
    'a3ReportIntervalRsrqInterFreq': '',
    'a3TimeToTriggerRsrqInterFreq': ''
}

RULE_1B_DEFAULT = {
    '${instance}': 8,
    'eutraCarrierInfo': 3725,
    'measurementBandwidth': 3,
    'a3ReportIntervalRsrpInterFreq': 1,
    'a3ReportIntervalRsrqInterFreq': 1,
    'a3TimeToTriggerRsrqInterFreq': 8
}
RULE_1B_L18 = {
    '${instance}': 8,
    'eutraCarrierInfo': 3725,
    'measurementBandwidth': 3,
    'a3ReportIntervalRsrpInterFreq': 1,
    'a3ReportIntervalRsrqInterFreq': 1,
    'a3TimeToTriggerRsrqInterFreq': 8
}
RULE_1B_L21 = {
    '${instance}': 8,
    'eutraCarrierInfo': 3725,
    'measurementBandwidth': 3,
    'a3ReportIntervalRsrpInterFreq': 1,
    'a3ReportIntervalRsrqInterFreq': 0,
    'a3TimeToTriggerRsrqInterFreq': 7
}
RULE_1B_L23 = {
    '${instance}': 8,
    'eutraCarrierInfo': 3725,
    'measurementBandwidth': 3,
    'a3ReportIntervalRsrpInterFreq': 0,
    'a3ReportIntervalRsrqInterFreq': '',
    'a3TimeToTriggerRsrqInterFreq': ''
}

RULE_1C_DEFAULT = {
    '${instance}': 2,
    'eutraCarrierInfo': 1226,
    'measurementBandwidth': 2,
    'a3ReportIntervalRsrpInterFreq': 1,
    'a3ReportIntervalRsrqInterFreq': 1,
    'a3TimeToTriggerRsrqInterFreq': 8
}
RULE_1C_L18 = {
    '${instance}': 2,
    'eutraCarrierInfo': 1226,
    'measurementBandwidth': 2,
    'a3ReportIntervalRsrpInterFreq': 1,
    'a3ReportIntervalRsrqInterFreq': 1,
    'a3TimeToTriggerRsrqInterFreq': 8
}
RULE_1C_L21 = {
    '${instance}': 2,
    'eutraCarrierInfo': 1226,
    'measurementBandwidth': 2,
    'a3ReportIntervalRsrpInterFreq': 1,
    'a3ReportIntervalRsrqInterFreq': 0,
    'a3TimeToTriggerRsrqInterFreq': 7
}
RULE_1C_L23 = {
    '${instance}': 2,
    'eutraCarrierInfo': 1226,
    'measurementBandwidth': 2,
    'a3ReportIntervalRsrpInterFreq': 0,
    'a3ReportIntervalRsrqInterFreq': '',
    'a3TimeToTriggerRsrqInterFreq': ''
}

RULE_1D_DEFAULT = {
    '${instance}': 3,
    'eutraCarrierInfo': 199,
    'measurementBandwidth': 3,
    'a3ReportIntervalRsrpInterFreq': 1,
    'a3ReportIntervalRsrqInterFreq': 1,
    'a3TimeToTriggerRsrqInterFreq': 8
}
RULE_1D_L18 = {
    '${instance}': 3,
    'eutraCarrierInfo': 199,
    'measurementBandwidth': 3,
    'a3ReportIntervalRsrpInterFreq': 1,
    'a3ReportIntervalRsrqInterFreq': 1,
    'a3TimeToTriggerRsrqInterFreq': 8
}
RULE_1D_L21 = {
    '${instance}': 3,
    'eutraCarrierInfo': 199,
    'measurementBandwidth': 3,
    'a3ReportIntervalRsrpInterFreq': 1,
    'a3ReportIntervalRsrqInterFreq': 0,
    'a3TimeToTriggerRsrqInterFreq': 7
}
RULE_1D_L23 = {
    '${instance}': 3,
    'eutraCarrierInfo': 199,
    'measurementBandwidth': 3,
    'a3ReportIntervalRsrpInterFreq': 0,
    'a3ReportIntervalRsrqInterFreq': '',
    'a3TimeToTriggerRsrqInterFreq': ''
}

RULE_1F_DEFAULT = {
    '${instance}': 5,
    'eutraCarrierInfo': 39250,
    'measurementBandwidth': 5,
    'a3ReportIntervalRsrpInterFreq': 1,
    'a3ReportIntervalRsrqInterFreq': 1,
    'a3TimeToTriggerRsrqInterFreq': 8
}
RULE_1F_L18 = {
    '${instance}': 5,
    'eutraCarrierInfo': 39250,
    'measurementBandwidth': 5,
    'a3ReportIntervalRsrpInterFreq': 1,
    'a3ReportIntervalRsrqInterFreq': 1,
    'a3TimeToTriggerRsrqInterFreq': 8
}
RULE_1F_L21 = {
    '${instance}': 5,
    'eutraCarrierInfo': 39250,
    'measurementBandwidth': 5,
    'a3ReportIntervalRsrpInterFreq': 1,
    'a3ReportIntervalRsrqInterFreq': 0,
    'a3TimeToTriggerRsrqInterFreq': 7
}
RULE_1F_L23 = {
    '${instance}': 5,
    'eutraCarrierInfo': 39250,
    'measurementBandwidth': 5,
    'a3ReportIntervalRsrpInterFreq': 0,
    'a3ReportIntervalRsrqInterFreq': '',
    'a3TimeToTriggerRsrqInterFreq': ''
}

RULE_1G_DEFAULT = {
    '${instance}': 6,
    'eutraCarrierInfo': 39448,
    'measurementBandwidth': 5,
    'a3ReportIntervalRsrpInterFreq': 1,
    'a3ReportIntervalRsrqInterFreq': 1,
    'a3TimeToTriggerRsrqInterFreq': 8
}
RULE_1G_L18 = {
    '${instance}': 6,
    'eutraCarrierInfo': 39448,
    'measurementBandwidth': 5,
    'a3ReportIntervalRsrpInterFreq': 1,
    'a3ReportIntervalRsrqInterFreq': 1,
    'a3TimeToTriggerRsrqInterFreq': 8
}
RULE_1G_L21 = {
    '${instance}': 6,
    'eutraCarrierInfo': 39448,
    'measurementBandwidth': 5,
    'a3ReportIntervalRsrpInterFreq': 1,
    'a3ReportIntervalRsrqInterFreq': 0,
    'a3TimeToTriggerRsrqInterFreq': 7
}
RULE_1G_L23 = {
    '${instance}': 6,
    'eutraCarrierInfo': 39448,
    'measurementBandwidth': 5,
    'a3ReportIntervalRsrpInterFreq': 0,
    'a3ReportIntervalRsrqInterFreq': '',
    'a3TimeToTriggerRsrqInterFreq': ''
}

RULE_1H_DEFAULT = {
    '${instance}': 7,
    'eutraCarrierInfo': 1228,
    'measurementBandwidth': 2,
    'a3ReportIntervalRsrpInterFreq': 1,
    'a3ReportIntervalRsrqInterFreq': 1,
    'a3TimeToTriggerRsrqInterFreq': 8
}
RULE_1H_L18 = {
    '${instance}': 7,
    'eutraCarrierInfo': 1228,
    'measurementBandwidth': 2,
    'a3ReportIntervalRsrpInterFreq': 1,
    'a3ReportIntervalRsrqInterFreq': 1,
    'a3TimeToTriggerRsrqInterFreq': 8
}
RULE_1H_L21 = {
    '${instance}': 7,
    'eutraCarrierInfo': 1228,
    'measurementBandwidth': 2,
    'a3ReportIntervalRsrpInterFreq': 1,
    'a3ReportIntervalRsrqInterFreq': 0,
    'a3TimeToTriggerRsrqInterFreq': 7
}
RULE_1H_L23 = {
    '${instance}': 7,
    'eutraCarrierInfo': 1228,
    'measurementBandwidth': 2,
    'a3ReportIntervalRsrpInterFreq': 0,
    'a3ReportIntervalRsrqInterFreq': '',
    'a3TimeToTriggerRsrqInterFreq': ''
}

RULE_1P_DEFAULT = {
    '${instance}': 4,
    'eutraCarrierInfo': 38100,
    'measurementBandwidth': 5,
    'a3ReportIntervalRsrpInterFreq': 1,
    'a3ReportIntervalRsrqInterFreq': 1,
    'a3TimeToTriggerRsrqInterFreq': 8
}
RULE_1P_L18 = {
    '${instance}': 4,
    'eutraCarrierInfo': 38100,
    'measurementBandwidth': 5,
    'a3ReportIntervalRsrpInterFreq': 1,
    'a3ReportIntervalRsrqInterFreq': 1,
    'a3TimeToTriggerRsrqInterFreq': 8
}
RULE_1P_L21 = {
    '${instance}': 4,
    'eutraCarrierInfo': 38100,
    'measurementBandwidth': 5,
    'a3ReportIntervalRsrpInterFreq': 1,
    'a3ReportIntervalRsrqInterFreq': 1,
    'a3TimeToTriggerRsrqInterFreq': 8
}
RULE_1P_L23 = {
    '${instance}': 4,
    'eutraCarrierInfo': 38100,
    'measurementBandwidth': 5,
    'a3ReportIntervalRsrpInterFreq': 1,
    'a3ReportIntervalRsrqInterFreq': 1,
    'a3TimeToTriggerRsrqInterFreq': 8
}

RULE_1I = {
    '${instance}': 1,
    'eutraCarrierInfo': 6300,
    'measurementBandwidth': 3
}

RULE_1J = {
    '${instance}': 6,
    'eutraCarrierInfo': 3624,
    'measurementBandwidth': 3
}

RULE_1K = {
    '${instance}': 2,
    'eutraCarrierInfo': 1288,
    'measurementBandwidth': 2
}

RULE_1L = {
    '${instance}': 3,
    'eutraCarrierInfo': 347,
    'measurementBandwidth': 3
}

RULE_1M = {
    '${instance}': 4,
    'eutraCarrierInfo': 323,
    'measurementBandwidth': 4
}

RULE_1N = {
    '${instance}': 5,
    'eutraCarrierInfo': 2850,
    'measurementBandwidth': 5
}

################################################################################
# INSTANCE PARAMETER RULES
################################################################################
RULE_1OOO_DEFAULT = [Action({
    'thresholdRsrpIFLBFilter': -110,
    'thresholdRsrqIFLBFilter': -140
})]
RULE_1OOO_L23 = [Action({
    'thresholdRsrpIFLBFilter': -110,
    'thresholdRsrqIFLBFilter': -140
})]

RULE_1AAA_DEFAULT = [Action({
    'thresholdRsrpIFLBFilter': -110,
    'thresholdRsrqIFLBFilter': -140
})]
RULE_1AAA_L23 = [Action({
    'thresholdRsrpIFLBFilter': -110,
    'thresholdRsrqIFLBFilter': -140
})]

RULE_1BBB_DEFAULT = [Action({
    'thresholdRsrpIFLBFilter': -108,
    'thresholdRsrqIFLBFilter': -140
})]
RULE_1BBB_L23 = [Action({
    'thresholdRsrpIFLBFilter': -108,
    'thresholdRsrqIFLBFilter': -140
})]

RULE_1CCC_DEFAULT = [Action({
    'thresholdRsrpIFLBFilter': -110,
    'thresholdRsrqIFLBFilter': -140
})]
RULE_1CCC_L23 = [Action({
    'thresholdRsrpIFLBFilter': -110,
    'thresholdRsrqIFLBFilter': -140
})]

RULE_1DDD_DEFAULT = [Action({
    'thresholdRsrpIFLBFilter': -110,
    'thresholdRsrqIFLBFilter': -140
})]
RULE_1DDD_L23 = [Action({
    'thresholdRsrpIFLBFilter': -110,
    'thresholdRsrqIFLBFilter': -140
})]

RULE_1FFF_DEFAULT = [Action({
    'thresholdRsrpIFLBFilter': -114,
    'thresholdRsrqIFLBFilter': -180
})]
RULE_1FFF_L23 = [Action({
    'thresholdRsrpIFLBFilter': -110,
    'thresholdRsrqIFLBFilter': -140
})]

RULE_1GGG_DEFAULT = [Action({
    'thresholdRsrpIFLBFilter': -114,
    'thresholdRsrqIFLBFilter': -180
})]
RULE_1GGG_L23 = [Action({
    'thresholdRsrpIFLBFilter': -110,
    'thresholdRsrqIFLBFilter': -140
})]

RULE_1HHH_DEFAULT = [Action({
    'thresholdRsrpIFLBFilter': -110,
    'thresholdRsrqIFLBFilter': -140
})]
RULE_1HHH_L23 = [Action({
    'thresholdRsrpIFLBFilter': -110,
    'thresholdRsrqIFLBFilter': -140
})]

RULE_1PPP_DEFAULT = [Action({
    'thresholdRsrpIFLBFilter': -110,
    'thresholdRsrqIFLBFilter': -140
})]
RULE_1PPP_L23 = [Action({
    'thresholdRsrpIFLBFilter': -110,
    'thresholdRsrqIFLBFilter': -140
})]

RULES_1XXX_DEFAULT = [
    Rule(f'{CLASS_ABBR}.Rule_1OOO_Default', [
        instance_condition(9)
    ], RULE_1OOO_DEFAULT),

    Rule(f'{CLASS_ABBR}.Rule_1AAA_Default', [
        instance_condition(1)
    ], RULE_1AAA_DEFAULT),

    Rule(f'{CLASS_ABBR}.Rule_1BBB_Default', [
        instance_condition(8)
    ], RULE_1BBB_DEFAULT),

    Rule(f'{CLASS_ABBR}.Rule_1CCC_Default', [
        instance_condition(2)
    ], RULE_1CCC_DEFAULT),

    Rule(f'{CLASS_ABBR}.Rule_1DDD_Default', [
        instance_condition(3)
    ], RULE_1DDD_DEFAULT),

    Rule(f'{CLASS_ABBR}.Rule_1FFF_Default', [
        instance_condition(5)
    ], RULE_1FFF_DEFAULT),

    Rule(f'{CLASS_ABBR}.Rule_1GGG_Default', [
        instance_condition(6)
    ], RULE_1GGG_DEFAULT),

    Rule(f'{CLASS_ABBR}.Rule_1HHH_Default', [
        instance_condition(7)
    ], RULE_1HHH_DEFAULT),

    Rule(f'{CLASS_ABBR}.Rule_1PPP_Default', [
        instance_condition(4)
    ], RULE_1PPP_DEFAULT)
]

RULES_1XXX_L23 = [
    Rule(f'{CLASS_ABBR}.Rule_1OOO_L23', [
        instance_condition(9)
    ], RULE_1OOO_L23),

    Rule(f'{CLASS_ABBR}.Rule_1AAA_L23', [
        instance_condition(1)
    ], RULE_1AAA_L23),

    Rule(f'{CLASS_ABBR}.Rule_1BBB_L23', [
        instance_condition(8)
    ], RULE_1BBB_L23),

    Rule(f'{CLASS_ABBR}.Rule_1CCC_L23', [
        instance_condition(2)
    ], RULE_1CCC_L23),

    Rule(f'{CLASS_ABBR}.Rule_1DDD_L23', [
        instance_condition(3)
    ], RULE_1DDD_L23),

    Rule(f'{CLASS_ABBR}.Rule_1FFF_L23', [
        instance_condition(5)
    ], RULE_1FFF_L23),

    Rule(f'{CLASS_ABBR}.Rule_1GGG_L23', [
        instance_condition(6)
    ], RULE_1GGG_L23),

    Rule(f'{CLASS_ABBR}.Rule_1HHH_L23', [
        instance_condition(7)
    ], RULE_1HHH_L23),

    Rule(f'{CLASS_ABBR}.Rule_1PPP_L23', [
        instance_condition(4)
    ], RULE_1PPP_L23)
]

RULE_1XXX_DEFAULT = RuleGroup(
    f'{CLASS_ABBR}.Rule_1XXX_Default', RULES_1XXX_DEFAULT)
RULE_1XXX_L23 = RuleGroup(f'{CLASS_ABBR}.Rule_1XXX_L23', RULES_1XXX_L23)

################################################################################
# INSTANCE PARAMETER RULES
################################################################################
RULE_1OOOO_L9 = [Action({
    'iFGroupPrio': 12,
    'iFPrio': 1
})]
RULE_1OOOO_DEFAULT = [Action({
    'iFGroupPrio': '',
    'iFPrio': ''
})]

RULE_1AAAA_L9 = [Action({
    'iFGroupPrio': 1,
    'iFPrio': 1
})]
RULE_1AAAA_DEFAULT = [Action({
    'iFGroupPrio': '',
    'iFPrio': ''
})]

RULE_1BBBB_L9 = [Action({
    'iFGroupPrio': 1,
    'iFPrio': 2
})]
RULE_1BBBB_DEFAULT = [Action({
    'iFGroupPrio': '',
    'iFPrio': ''
})]

RULE_1CCCC_L9 = [Action({
    'iFGroupPrio': 12,
    'iFPrio': 1
})]
RULE_1CCCC_DEFAULT = [Action({
    'iFGroupPrio': '',
    'iFPrio': ''
})]

RULE_1DDDD_L9 = [Action({
    'iFGroupPrio': 12,
    'iFPrio': 2
})]
RULE_1DDDD_DEFAULT = [Action({
    'iFGroupPrio': '',
    'iFPrio': ''
})]

RULE_1FFFF_L9 = [Action({
    'iFGroupPrio': 12,
    'iFPrio': 3
})]
RULE_1FFFF_DEFAULT = [Action({
    'iFGroupPrio': '',
    'iFPrio': ''
})]

RULE_1GGGG_L9 = [Action({
    'iFGroupPrio': 12,
    'iFPrio': 4
})]
RULE_1GGGG_DEFAULT = [Action({
    'iFGroupPrio': '',
    'iFPrio': ''
})]

RULE_1HHHH_L9 = [Action({
    'iFGroupPrio': 12,
    'iFPrio': 6
})]
RULE_1HHHH_DEFAULT = [Action({
    'iFGroupPrio': '',
    'iFPrio': ''
})]

RULE_1PPPP_L9 = [Action({
    'iFGroupPrio': 12,
    'iFPrio': 7
})]
RULE_1PPPP_DEFAULT = [Action({
    'iFGroupPrio': '',
    'iFPrio': ''
})]

RULE_1IIII_L9 = [Action({
    'iFGroupPrio': 12,
    'iFPrio': 1
})]
RULE_1IIII_DEFAULT = [Action({
    'iFGroupPrio': '',
    'iFPrio': ''
})]

RULE_1JJJJ_L9 = [Action({
    'iFGroupPrio': 12,
    'iFPrio': 2
})]
RULE_1JJJJ_DEFAULT = [Action({
    'iFGroupPrio': '',
    'iFPrio': ''
})]

RULE_1KKKK_L9 = [Action({
    'iFGroupPrio': 12,
    'iFPrio': 3
})]
RULE_1KKKK_DEFAULT = [Action({
    'iFGroupPrio': '',
    'iFPrio': ''
})]

RULE_1LLLL_L9 = [Action({
    'iFGroupPrio': 12,
    'iFPrio': 4
})]
RULE_1LLLL_DEFAULT = [Action({
    'iFGroupPrio': '',
    'iFPrio': ''
})]

RULE_1MMMM_L9 = [Action({
    'iFGroupPrio': 12,
    'iFPrio': 5
})]
RULE_1MMMM_DEFAULT = [Action({
    'iFGroupPrio': '',
    'iFPrio': ''
})]

RULE_1NNNN_L9 = [Action({
    'iFGroupPrio': 12,
    'iFPrio': 6
})]
RULE_1NNNN_DEFAULT = [Action({
    'iFGroupPrio': '',
    'iFPrio': ''
})]


RULES_1XXXX_DEFAULT = [
    Rule(f'{CLASS_ABBR}.Rule_1OOOO_Default', [
        instance_condition(9)
    ], RULE_1OOOO_DEFAULT),

    Rule(f'{CLASS_ABBR}.Rule_1AAAA_Default', [
        instance_condition(1)
    ], RULE_1AAAA_DEFAULT),

    Rule(f'{CLASS_ABBR}.Rule_1BBBB_Default', [
        instance_condition(8)
    ], RULE_1BBBB_DEFAULT),

    Rule(f'{CLASS_ABBR}.Rule_1CCCC_Default', [
        instance_condition(2)
    ], RULE_1CCCC_DEFAULT),

    Rule(f'{CLASS_ABBR}.Rule_1DDDD_Default', [
        instance_condition(3)
    ], RULE_1DDDD_DEFAULT),

    Rule(f'{CLASS_ABBR}.Rule_1FFFF_Default', [
        instance_condition(5)
    ], RULE_1FFFF_DEFAULT),

    Rule(f'{CLASS_ABBR}.Rule_1GGGG_Default', [
        instance_condition(6)
    ], RULE_1GGGG_DEFAULT),

    Rule(f'{CLASS_ABBR}.Rule_1HHHH_Default', [
        instance_condition(7)
    ], RULE_1HHHH_DEFAULT),

    Rule(f'{CLASS_ABBR}.Rule_1PPPP_Default', [
        instance_condition(4)
    ], RULE_1PPPP_DEFAULT),

    Rule(f'{CLASS_ABBR}.Rule_1IIII_Default', [
        instance_condition(1)
    ], RULE_1IIII_DEFAULT),

    Rule(f'{CLASS_ABBR}.Rule_1JJJJ_Default', [
        instance_condition(6)
    ], RULE_1JJJJ_DEFAULT),

    Rule(f'{CLASS_ABBR}.Rule_1KKKK_Default', [
        instance_condition(2)
    ], RULE_1KKKK_DEFAULT),

    Rule(f'{CLASS_ABBR}.Rule_1LLLL_Default', [
        instance_condition(3)
    ], RULE_1LLLL_DEFAULT),

    Rule(f'{CLASS_ABBR}.Rule_1MMMM_Default', [
        instance_condition(4)
    ], RULE_1MMMM_DEFAULT),

    Rule(f'{CLASS_ABBR}.Rule_1NNNN_Default', [
        instance_condition(5)
    ], RULE_1NNNN_DEFAULT),
]

RULES_1XXXX_L9 = [
    Rule(f'{CLASS_ABBR}.Rule_1OOO)_L9', [
        instance_condition(9)
    ], RULE_1OOOO_L9),

    Rule(f'{CLASS_ABBR}.Rule_1AAAA_L9', [
        instance_condition(1)
    ], RULE_1AAAA_L9),

    Rule(f'{CLASS_ABBR}.Rule_1BBBB_L9', [
        instance_condition(8)
    ], RULE_1BBBB_L9),

    Rule(f'{CLASS_ABBR}.Rule_1CCCC_L9', [
        instance_condition(2)
    ], RULE_1CCCC_L9),

    Rule(f'{CLASS_ABBR}.Rule_1DDDD_L9', [
        instance_condition(3)
    ], RULE_1DDDD_L9),

    Rule(f'{CLASS_ABBR}.Rule_1FFFF_L9', [
        instance_condition(5)
    ], RULE_1FFFF_L9),

    Rule(f'{CLASS_ABBR}.Rule_1GGGG_L9', [
        instance_condition(6)
    ], RULE_1GGGG_L9),

    Rule(f'{CLASS_ABBR}.Rule_1HHHH_L9', [
        instance_condition(7)
    ], RULE_1HHHH_L9),

    Rule(f'{CLASS_ABBR}.Rule_1PPPP_L9', [
        instance_condition(4)
    ], RULE_1PPPP_L9),

    Rule(f'{CLASS_ABBR}.Rule_1IIII_L9', [
        instance_condition(1)
    ], RULE_1IIII_L9),

    Rule(f'{CLASS_ABBR}.Rule_1JJJJ_L9', [
        instance_condition(6)
    ], RULE_1JJJJ_L9),

    Rule(f'{CLASS_ABBR}.Rule_1KKKK_L9', [
        instance_condition(2)
    ], RULE_1KKKK_L9),

    Rule(f'{CLASS_ABBR}.Rule_1LLLL_L9', [
        instance_condition(3)
    ], RULE_1LLLL_L9),

    Rule(f'{CLASS_ABBR}.Rule_1MMMM_L9', [
        instance_condition(4)
    ], RULE_1MMMM_L9),

    Rule(f'{CLASS_ABBR}.Rule_1NNNN_L9', [
        instance_condition(5)
    ], RULE_1NNNN_L9)
]

RULE_1XXXX_DEFAULT = RuleGroup(
    f'{CLASS_ABBR}.Rule_1XXX_Default', RULES_1XXXX_DEFAULT)
RULE_1XXXX_L9 = RuleGroup(f'{CLASS_ABBR}.Rule_1XXX_L9', RULES_1XXXX_L9)

################################################################################
# INSTANCE PARAMETER RULES
################################################################################
RULE_3A_3AB_3AC = [Action({
    'a3OffsetRsrpInterFreqQci1': '',
    'a3OffsetRsrqInterFreq': '',
    'hysA3OffsetRsrqInterFreq': '',
    'interPresAntP': 1,
    'measQuantInterFreq': 0,
    'threshold3aInterFreqQci1': 26,
    'thresholdRsrpIFSBFilter': '',
    'a3ReportIntervalRsrqInterFreq': 1,
    'a3TimeToTriggerRsrpInterFreq': 8,
    'a5ReportIntervalRsrqInterFreq': '',
    'a5TimeToTriggerRsrqInterFreq': '',
    'hysThreshold3RsrqInterFreq': '',
    'threshold3aRsrqInterFreq': '',
    'threshold3RsrqInterFreq': ''
})]
RULE_3C = [Action({
    'a3OffsetRsrpInterFreqQci1': 2,
    'a3OffsetRsrqInterFreq': 30,
    'hysA3OffsetRsrqInterFreq': 30,
    'interPresAntP': 0,
    'measQuantInterFreq': 2,
    'threshold3aInterFreqQci1': 26,
    'thresholdRsrpIFSBFilter': -140,
    'a3ReportIntervalRsrqInterFreq': 2,
    'a3TimeToTriggerRsrpInterFreq': 6,
    'a5ReportIntervalRsrqInterFreq': 4,
    'a5TimeToTriggerRsrqInterFreq': 0,
    'hysThreshold3RsrqInterFreq': 1,
    'threshold3aRsrqInterFreq': -29,
    'threshold3RsrqInterFreq': -6
})]
RULE_3B = [Action({
    'a3OffsetRsrpInterFreqQci1': 2,
    'a3OffsetRsrqInterFreq': 30,
    'hysA3OffsetRsrqInterFreq': 30,
    'interPresAntP': 0,
    'measQuantInterFreq': 2,
    'threshold3aInterFreqQci1': 32,
    'thresholdRsrpIFSBFilter': -140,
    'a3ReportIntervalRsrqInterFreq': 2,
    'a3TimeToTriggerRsrpInterFreq': 6,
    'a5ReportIntervalRsrqInterFreq': 4,
    'a5TimeToTriggerRsrqInterFreq': 0,
    'hysThreshold3RsrqInterFreq': 1,
    'threshold3aRsrqInterFreq': -29,
    'threshold3RsrqInterFreq': -6
})]
RULE_3A_3AA = [Action({
    'a3OffsetRsrpInterFreqQci1': '',
    'a3OffsetRsrqInterFreq': '',
    'hysA3OffsetRsrqInterFreq': '',
    'interPresAntP': 1,
    'measQuantInterFreq': 0,
    'threshold3aInterFreqQci1': 26,
    'thresholdRsrpIFSBFilter': '',
    'a3ReportIntervalRsrqInterFreq': 1,
    'a3TimeToTriggerRsrpInterFreq': 8,
    'a5ReportIntervalRsrqInterFreq': '',
    'a5TimeToTriggerRsrqInterFreq': '',
    'hysThreshold3RsrqInterFreq': '',
    'threshold3aRsrqInterFreq': '',
    'threshold3RsrqInterFreq': ''
})]

RULES_3 = [
    Rule(f'{CLASS_ABBR}.Rule_3A_3AB_3AC', [
        is_vfuk, is_l1800
    ], RULE_3A_3AB_3AC),
    Rule(f'{CLASS_ABBR}.Rule_3A_3AB_3AC', [
        is_vfuk, is_l2600
    ], RULE_3A_3AB_3AC),
    Rule(f'{CLASS_ABBR}.Rule_3C', [
        is_vfuk, is_l2100
    ], RULE_3C),
    Rule(f'{CLASS_ABBR}.Rule_3B', [
        is_vfuk, is_l800, is_rc3
    ], RULE_3B),
    Rule(f'{CLASS_ABBR}.Rule_3B', [
        is_vfuk, is_l900, is_rc3
    ], RULE_3B),
    Rule(f'{CLASS_ABBR}.Rule_3A_3AA', [
        is_vfuk, is_l800, is_not_rc3
    ], RULE_3A_3AA),
    Rule(f'{CLASS_ABBR}.Rule_3A_3AA', [
        is_vfuk, is_l900, is_not_rc3
    ], RULE_3A_3AA)
]

RULE_3 = RuleGroup(f'{CLASS_ABBR}.Rule_3', RULES_3)


################################################################################
################################################################################

RULES = [RULE_3]

################################################################################
################################################################################


class RuleSetLNHOIF(RuleSet):

    # TODO: fine tune the instance creation rules.  doc is ambiguous
    #       especially with regard creation of VF objects...

    @property
    def instance_data(self):

        ########################################################################
        # INSTANCE RULES
        ########################################################################
        INSTANCE_DATA = [
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1O_Default',
                           fn=create_instance_o),
                 is_not_l1800, is_not_l2100_10mhz, is_not_l2300],
                RULE_1O_DEFAULT, [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1O_L18',
                           fn=create_instance_o),
                 is_l1800], RULE_1O_L18, [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1O_L21',
                           fn=create_instance_o),
                 is_l2100_10mhz], RULE_1O_L21, [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1O_L23',
                           fn=create_instance_o),
                 is_l2300], RULE_1O_L23, [self.data]
            ),

            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1A_Default',
                           fn=create_instance_a),
                 is_not_l1800, is_not_l2100_10mhz, is_not_l2300],
                RULE_1A_DEFAULT, [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1A_L18',
                           fn=create_instance_a),
                 is_l1800], RULE_1A_L18, [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1A_L21',
                           fn=create_instance_a),
                 is_l2100_10mhz], RULE_1A_L21, [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1A_L23',
                           fn=create_instance_a),
                 is_l2300], RULE_1A_L23, [self.data]
            ),

            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1B_Default',
                           fn=create_instance_b),
                 is_not_l1800, is_not_l2100_10mhz, is_not_l2300],
                RULE_1B_DEFAULT, [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1B_L18',
                           fn=create_instance_b),
                 is_l1800], RULE_1B_L18, [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1B_L21',
                           fn=create_instance_b),
                 is_l2100_10mhz], RULE_1B_L21, [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1B_L23',
                           fn=create_instance_b),
                 is_l2300], RULE_1B_L23, [self.data]
            ),

            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1C_Default',
                           fn=create_instance_c),
                 is_not_l1800, is_not_l2100_10mhz, is_not_l2300],
                RULE_1C_DEFAULT, [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1C_L18',
                           fn=create_instance_c),
                 is_l1800], RULE_1C_L18, [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1C_L21',
                           fn=create_instance_c),
                 is_l2100_10mhz], RULE_1C_L21, [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1C_L23',
                           fn=create_instance_c),
                 is_l2300], RULE_1C_L23, [self.data]
            ),

            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1D_Default',
                           fn=create_instance_d),
                 is_not_l1800, is_not_l2100_10mhz, is_not_l2300],
                RULE_1D_DEFAULT, [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1D_L18',
                           fn=create_instance_d),
                 is_l1800], RULE_1D_L18, [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1D_L21',
                           fn=create_instance_d),
                 is_l2100_10mhz], RULE_1D_L21, [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1D_L23',
                           fn=create_instance_d),
                 is_l2300], RULE_1D_L23, [self.data]
            ),

            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1F_Default',
                           fn=create_instance_f),
                 is_not_l1800, is_not_l2100_10mhz, is_not_l2300],
                RULE_1F_DEFAULT, [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1F_L18',
                           fn=create_instance_f),
                 is_l1800], RULE_1F_L18, [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1F_L21',
                           fn=create_instance_f),
                 is_l2100_10mhz], RULE_1F_L21, [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1F_L23',
                           fn=create_instance_f),
                 is_l2300], RULE_1F_L23, [self.data]
            ),

            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1G_Default',
                           fn=create_instance_g),
                 is_not_l1800, is_not_l2100_10mhz, is_not_l2300],
                RULE_1G_DEFAULT, [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1G_L18',
                           fn=create_instance_g),
                 is_l1800], RULE_1G_L18, [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1G_L21',
                           fn=create_instance_g),
                 is_l2100_10mhz], RULE_1G_L21, [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1G_L23',
                           fn=create_instance_g),
                 is_l2300], RULE_1G_L23, [self.data]
            ),

            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1H_Default',
                           fn=create_instance_h),
                 is_not_l1800, is_not_l2100_10mhz, is_not_l2300],
                RULE_1H_DEFAULT, [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1H_L18',
                           fn=create_instance_h),
                 is_l1800], RULE_1H_L18, [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1H_L21',
                           fn=create_instance_h),
                 is_l2100_10mhz], RULE_1H_L21, [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1H_L23',
                           fn=create_instance_h),
                 is_l2300], RULE_1H_L23, [self.data]
            ),

            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1P_Default',
                           fn=create_instance_p),
                 is_not_l1800, is_not_l2100_10mhz, is_not_l2300],
                RULE_1P_DEFAULT, [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1P_L18',
                           fn=create_instance_p),
                 is_l1800], RULE_1P_L18, [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1P_L21',
                           fn=create_instance_p),
                 is_l2100_10mhz], RULE_1P_L21, [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1P_L23',
                           fn=create_instance_p),
                 is_l2300], RULE_1P_L23, [self.data]
            ),

            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1I_Default',
                           fn=create_instance_i)],
                RULE_1I, [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1J_Default',
                           fn=create_instance_j)],
                RULE_1J, [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1K_Default',
                           fn=create_instance_k)],
                RULE_1K, [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1L_Default',
                           fn=create_instance_l)],
                RULE_1L, [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1M_Default',
                           fn=create_instance_m)],
                RULE_1M, [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1N_Default',
                           fn=create_instance_n)],
                RULE_1N, [self.data]
            )
        ]

        return INSTANCE_DATA

    def apply(self):

        fact = Fact(self.data)
        instance_data = copy.deepcopy(self.instance_data)
        global_rules = copy.deepcopy(RULES)

        if is_tefuk.evaluate(fact):
            if is_l2300.evaluate(fact):
                rules1 = copy.deepcopy([RULE_1XXX_L23])
            else:
                rules1 = copy.deepcopy([RULE_1XXX_DEFAULT])
        else:
            rules1 = []

        if l900_co_sited.evaluate(fact):
            rules2 = copy.deepcopy([RULE_1XXXX_L9])
        else:
            rules2 = copy.deepcopy([RULE_1XXXX_DEFAULT])

        rules = [*rules1, *rules2]

        self.multiple_instances(
            CLASS_ABBR, instance_data, fact, rules, global_rules)
