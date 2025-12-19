import copy
import logging

import common.customers.tefuk.constants as constants
from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import (Action, Condition,
                                                        Fact, Rule, RuleGroup)
from common.customers.tefuk.design.rules.engine.conditions import (
    is_l800, is_l800_or_l900, is_l900, is_l2100, is_not_l800, is_not_l900,
    is_not_l2100, is_not_rc3, is_rc3, is_vfuk)

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'LNHOW'


def create_instance_tef_l7_l8_l9(fact, *args):
    item = args[2]
    condition = all([
        item.is_tefuk,
        any([
            item.is_l700,
            item.is_l800,
            item.is_l900
        ])
    ])
    return condition


def create_instance_tef_l18_l21_l23(fact, *args):
    item = args[2]
    condition = all([
        item.is_tefuk,
        any([
            item.is_l1800,
            item.is_l2100,
            item.is_l2300
        ])
    ])
    return condition


def create_instance_u9_vf_l8_l9(fact, *args):
    item = args[2]
    condition = all([
        item.is_vfuk,
        any([
            item.is_l800,
            item.is_l900
        ]),
        any([
            item.has_layer(constants.LAYER_VF_U9_F8),
            item.has_layer(constants.LAYER_VF_U9_F9)
        ])
    ])
    return condition


def create_instance_u9_vf_l18_l21_l26(fact, *args):
    item = args[2]
    condition = all([
        item.is_vfuk,
        any([
            item.is_l1800,
            item.is_l2100,
            item.is_l2600
        ]),
        any([
            item.has_layer(constants.LAYER_VF_U9_F8),
            item.has_layer(constants.LAYER_VF_U9_F9)
        ])
    ])
    return condition


def create_instance_u21_vf_l8_l9(fact, *args):
    item = args[2]
    condition = all([
        item.is_vfuk,
        not item.is_nbiot,
        any([
            item.is_l800,
            item.is_l900
        ]),
        any([
            item.has_layer(constants.LAYER_VF_U21_F5),
            item.has_layer(constants.LAYER_VF_U21_F6)
        ])
    ])
    return condition


def create_instance_u21_vf_l18_l21_l26(fact, *args):
    item = args[2]
    condition = all([
        item.is_vfuk,
        not item.is_nbiot,
        any([
            item.is_l1800,
            item.is_l2100,
            item.is_l2600
        ]),
        any([
            item.has_layer(constants.LAYER_VF_U21_F5),
            item.has_layer(constants.LAYER_VF_U21_F6)
        ])
    ])
    return condition


################################################################################
# INSTANCE RULES
################################################################################
RULE_1P_1A_1B = {
    '${instance}': 2,
    'utraCarrierFreq': 2963,
    'b2TimeToTriggerUtraMeas': 8,
    'b2Threshold2UtraEcn0': 20,
    'b2Threshold2UtraEcn0Qci1': 24,
    'b2Threshold1RsrqUtra': -200,
    'b2Threshold1RsrqUtraQci1': -200,
    'b2TimeToTriggerRsrqUtraMeas': 14,
    'hysB2ThresholdRsrqUtra': 0,
    'reportIntervalRsrqUtra': 3
}
RULE_1C_1CC_1CCC = {
    '${instance}': 2,
    'utraCarrierFreq': 2963,
    'b2TimeToTriggerUtraMeas': 10,
    'b2Threshold2UtraEcn0': 49,
    'b2Threshold2UtraEcn0Qci1': 49,
    'b2Threshold1RsrqUtra': '',
    'b2Threshold1RsrqUtraQci1': '',
    'b2TimeToTriggerRsrqUtraMeas': '',
    'hysB2ThresholdRsrqUtra': '',
    'reportIntervalRsrqUtra': ''
}
RULE_1Q_1D_1E = {
    '${instance}': 3,
    'utraCarrierFreq': 3050,
    'b2TimeToTriggerUtraMeas': 8,
    'b2Threshold2UtraEcn0': 20,
    'b2Threshold2UtraEcn0Qci1': 24,
    'b2Threshold1RsrqUtra': -200,
    'b2Threshold1RsrqUtraQci1': -200,
    'b2TimeToTriggerRsrqUtraMeas': 14,
    'hysB2ThresholdRsrqUtra': 0,
    'reportIntervalRsrqUtra': 3
}
RULE_1F_1FF_1FFF = {
    '${instance}': 3,
    'utraCarrierFreq': 3050,
    'b2TimeToTriggerUtraMeas': 10,
    'b2Threshold2UtraEcn0': 49,
    'b2Threshold2UtraEcn0Qci1': 49,
    'b2Threshold1RsrqUtra': '',
    'b2Threshold1RsrqUtraQci1': '',
    'b2TimeToTriggerRsrqUtraMeas': '',
    'hysB2ThresholdRsrqUtra': '',
    'reportIntervalRsrqUtra': ''
}
RULE_1R_1G_1H = {
    '${instance}': 1,
    'utraCarrierFreq': 10637,
    'b2TimeToTriggerUtraMeas': 8,
    'b2Threshold2UtraEcn0': 20,
    'b2Threshold2UtraEcn0Qci1': 24,
    'b2Threshold1RsrqUtra': -200,
    'b2Threshold1RsrqUtraQci1': -200,
    'b2TimeToTriggerRsrqUtraMeas': 14,
    'hysB2ThresholdRsrqUtra': 0,
    'reportIntervalRsrqUtra': 3
}
RULE_1I_1II_1III = {
    '${instance}': 1,
    'utraCarrierFreq': 10637,
    'b2TimeToTriggerUtraMeas': 10,
    'b2Threshold2UtraEcn0': 49,
    'b2Threshold2UtraEcn0Qci1': 49,
    'b2Threshold1RsrqUtra': '',
    'b2Threshold1RsrqUtraQci1': '',
    'b2TimeToTriggerRsrqUtraMeas': '',
    'hysB2ThresholdRsrqUtra': '',
    'reportIntervalRsrqUtra': ''
}


RULE_1J = {
    '${instance}': 1,
    'utraCarrierFreq': 2938,
    'b2Threshold1UtraQci1': 55,
    'maxNumCsfbTargets': 16,
    'b2Threshold2UtraEcn0Qci1': 32
}
RULE_1K = {
    '${instance}': 1,
    'utraCarrierFreq': 2938,
    'b2Threshold1UtraQci1': 22,
    'maxNumCsfbTargets': 16,
    'b2Threshold2UtraEcn0Qci1': 44
}
RULE_1L = {
    '${instance}': 2,
    'utraCarrierFreq': 10687,
    'b2Threshold1UtraQci1': 55,
    'maxNumCsfbTargets': 32,
    'b2Threshold2UtraEcn0Qci1': 32
}
RULE_1M = {
    '${instance}': 2,
    'utraCarrierFreq': 10687,
    'b2Threshold1UtraQci1': 22,
    'maxNumCsfbTargets': 32,
    'b2Threshold2UtraEcn0Qci1': 44
}
RULE_1N = {
    '${instance}': 3,
    'utraCarrierFreq': 2938,
    'b2Threshold1UtraQci1': 55,
    'maxNumCsfbTargets': 16,
    'b2Threshold2UtraEcn0Qci1': 32
}
RULE_1O = {
    '${instance}': 3,
    'utraCarrierFreq': 2938,
    'b2Threshold1UtraQci1': 22,
    'maxNumCsfbTargets': 16,
    'b2Threshold2UtraEcn0Qci1': 44
}

################################################################################
# RULE 3
################################################################################
RULE_3A = [Action({
    'b2Threshold1RsrqUtra': '',
    'b2Threshold1RsrqUtraQci1': '',
    'b2TimeToTriggerRsrqUtraMeas': '',
    'hysB2ThresholdRsrqUtra': '',
    'reportIntervalRsrqUtra': ''
})]
RULE_3B = [Action({
    'b2Threshold1RsrqUtra': -185,
    'b2Threshold1RsrqUtraQci1': -175,
    'b2TimeToTriggerRsrqUtraMeas': 8,
    'hysB2ThresholdRsrqUtra': 0,
    'reportIntervalRsrqUtra': 3
})]
RULE_3C = [Action({
    'b2Threshold1RsrqUtra': -185,
    'b2Threshold1RsrqUtraQci1': -175,
    'b2TimeToTriggerRsrqUtraMeas': 8,
    'hysB2ThresholdRsrqUtra': 0,
    'reportIntervalRsrqUtra': 3
})]


RULES_3 = [
    Rule(f'{CLASS_ABBR}.Rule_3B', [is_vfuk, is_l800, is_rc3], RULE_3B),
    Rule(f'{CLASS_ABBR}.Rule_3C', [is_vfuk, is_l2100], RULE_3B),
    Rule(f'{CLASS_ABBR}.Rule_3A', [is_vfuk], RULE_3B)
]

RULE_3 = RuleGroup(f'{CLASS_ABBR}.Rule_3', RULES_3)

################################################################################
################################################################################

RULES = [RULE_3]

################################################################################
################################################################################


class RuleSetLNHOW(RuleSet):

    @property
    def instance_data(self):
        ########################################################################
        # INSTANCE CREATION LOGIC/DATA
        ########################################################################
        INSTANCE_DATA = [
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1P_1A_1B',
                           fn=create_instance_tef_l7_l8_l9)],
                RULE_1P_1A_1B,
                [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1C_1CC_1CCC',
                           fn=create_instance_tef_l18_l21_l23)],
                RULE_1C_1CC_1CCC,
                [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1Q_1D_1E',
                           fn=create_instance_tef_l7_l8_l9)],
                RULE_1Q_1D_1E,
                [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1F_1FF_1FFF',
                           fn=create_instance_tef_l18_l21_l23)],
                RULE_1F_1FF_1FFF,
                [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1R_1G_1H',
                           fn=create_instance_tef_l7_l8_l9)],
                RULE_1R_1G_1H,
                [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1I_1II_1III',
                           fn=create_instance_tef_l18_l21_l23)],
                RULE_1I_1II_1III,
                [self.data]
            ),


            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1J',
                           fn=create_instance_u9_vf_l8_l9)],
                RULE_1J,
                [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1K',
                           fn=create_instance_u9_vf_l18_l21_l26)],
                RULE_1K,
                [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1L',
                           fn=create_instance_u21_vf_l8_l9)],
                RULE_1L,
                [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1M',
                           fn=create_instance_u21_vf_l18_l21_l26)],
                RULE_1M,
                [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1N',
                           fn=create_instance_u9_vf_l8_l9)],
                RULE_1N,
                [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1O',
                           fn=create_instance_u9_vf_l18_l21_l26)],
                RULE_1O,
                [self.data]
            )
        ]

        return INSTANCE_DATA

    def _rule_3a(self, instance, instance_pars):
        if all([
            self.data.is_vfuk,
            not any([
                all([
                    self.data.is_l800,
                    self.data.ems == constants.EMS_NOK3
                ]),
                all([
                    self.data.is_l900,
                    self.data.ems == constants.EMS_NOK3
                ]),
                self.data.is_l2100
            ])
        ]):
            instance_pars.update(RULE_3A)

        return instance_pars

    def _rule_3b(self, instance, instance_pars):
        if all([
            self.data.is_vfuk,
            any([
                all([
                    self.data.is_l800,
                    self.data.ems == constants.EMS_NOK3
                ]),
                all([
                    self.data.is_l900,
                    self.data.ems == constants.EMS_NOK3
                ])
            ])
        ]):
            instance_pars.update(RULE_3B)

        return instance_pars

    def _rule_3c(self, instance, instance_pars):
        if all([
            self.data.is_vfuk,
            self.data.is_l2100
        ]):
            instance_pars.update(RULE_3C)

        return instance_pars

    def apply(self):

        fact = Fact(self.data)
        instance_data = copy.deepcopy(self.instance_data)
        global_rules = copy.deepcopy(RULES)

        self.multiple_instances(
            CLASS_ABBR, instance_data, fact, None, global_rules)
