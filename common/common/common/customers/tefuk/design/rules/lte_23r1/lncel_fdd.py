import copy
import logging

from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import (Action, Fact, Rule,
                                                        RuleGroup)
from common.customers.tefuk.design.rules.engine.conditions import (
    is_dss_cell, is_fdd, is_l700, is_l800, is_l900, is_l1800, is_l2100,
    is_l2100_10mhz, is_l2100_15mhz, is_l2600, is_macro_cell, is_mimo_2x2,
    is_mimo_4x2, is_mimo_4x4, is_mimo_disabled, is_not_dss_cell, is_not_l1800,
    is_not_l2100_15mhz, is_not_l2600, is_sector_14, is_sector_25, is_sector_36,
    is_sector_123, is_sector_147, is_sector_258, is_sector_369, is_sector_456,
    is_sector_789, is_small_cell, is_tefuk, is_vfuk)

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'LNCEL_FDD'

################################################################################
# RULE 1
################################################################################
RULE_1A = [Action({
    'dlChBw': 100,
    'ulChBw': 100,
    'earfcnDL': 6400,
    'earfcnUL': 24400,
    'dlRsBoost': 1000,
    'maxNumUeDl': 10,
    'maxNumUeUl': 10,
    'actCatM': 1,
    'catMProfId': 0
})]
RULE_1L = [Action({
    'dlChBw': 100,
    'ulChBw': 100,
    'earfcnDL': 9260,
    'earfcnUL': 27260,
    'dlRsBoost': 1000,
    'maxNumUeDl': 10,
    'maxNumUeUl': 10,
    'actCatM': 0,
    'catMProfId': ''
})]
RULE_1B = [Action({
    'dlChBw': 100,
    'ulChBw': 100,
    'earfcnDL': 3725,
    'earfcnUL': 21725,
    'dlRsBoost': 1300,
    'maxNumUeDl': 10,
    'maxNumUeUl': 10,
    'actCatM': 0,
    'catMProfId': ''
})]
RULE_1C = [Action({
    'dlChBw': 50,
    'ulChBw': 50,
    'earfcnDL': 1226,
    'earfcnUL': 19226,
    'dlRsBoost': 700,
    'maxNumUeDl': 7,
    'maxNumUeUl': 7,
    'actCatM': 0,
    'catMProfId': ''
})]
RULE_1CC = [Action({
    'dlChBw': 50,
    'ulChBw': 50,
    'earfcnDL': 1228,
    'earfcnUL': 19228,
    'dlRsBoost': 700,
    'maxNumUeDl': 7,
    'maxNumUeUl': 7,
    'actCatM': 0,
    'catMProfId': ''
})]
RULE_1D = [Action({
    'dlChBw': 100,
    'ulChBw': 100,
    'earfcnDL': 199,
    'earfcnUL': 18199,
    'dlRsBoost': 1300,
    'maxNumUeDl': 10,
    'maxNumUeUl': 10,
    'actCatM': 0,
    'catMProfId': ''
})]
RULE_1F = [Action({
    'dlChBw': 100,
    'ulChBw': 100,
    'earfcnDL': 6300,
    'earfcnUL': 24300,
    'dlRsBoost': 1000,
    'maxNumUeDl': 10,
    'maxNumUeUl': 10
})]
RULE_1G = [Action({
    'dlChBw': 100,
    'ulChBw': 100,
    'earfcnDL': 3624,
    'earfcnUL': 21624,
    'dlRsBoost': 1000,
    'maxNumUeDl': 10,
    'maxNumUeUl': 10
})]
RULE_1H = [Action({
    'dlChBw': 50,
    'ulChBw': 50,
    'earfcnDL': 1288,
    'earfcnUL': 19288,
    'dlRsBoost': 700,
    'maxNumUeDl': 7,
    'maxNumUeUl': 7
})]
RULE_1I = [Action({
    'dlChBw': 100,
    'ulChBw': 100,
    'earfcnDL': 347,
    'earfcnUL': 18347,
    'dlRsBoost': 1000,
    'maxNumUeDl': 10,
    'maxNumUeUl': 10
})]
RULE_1J = [Action({
    'dlChBw': 150,
    'ulChBw': 150,
    'earfcnDL': 323,
    'earfcnUL': 18323,
    'dlRsBoost': 1000,
    'maxNumUeDl': 17,
    'maxNumUeUl': 17
})]
RULE_1K = [Action({
    'dlChBw': 200,
    'ulChBw': 200,
    'earfcnDL': 2850,
    'earfcnUL': 20850,
    'dlRsBoost': 700,
    'maxNumUeDl': 20,
    'maxNumUeUl': 20
})]

RULES_1 = [
    Rule(f'{CLASS_ABBR}.Rule_1A', [is_tefuk, is_l800], RULE_1A),
    Rule(f'{CLASS_ABBR}.Rule_1L', [is_tefuk, is_l700], RULE_1L),
    Rule(f'{CLASS_ABBR}.Rule_1B', [is_tefuk, is_l900], RULE_1B),
    Rule(f'{CLASS_ABBR}.Rule_1C', [
         is_tefuk, is_l1800, is_macro_cell], RULE_1C),
    Rule(f'{CLASS_ABBR}.Rule_1CC', [
         is_tefuk, is_l1800, is_small_cell], RULE_1CC),
    Rule(f'{CLASS_ABBR}.Rule_1D', [is_tefuk, is_l2100], RULE_1D),
    Rule(f'{CLASS_ABBR}.Rule_1F', [is_vfuk, is_l800], RULE_1F),
    Rule(f'{CLASS_ABBR}.Rule_1G', [is_vfuk, is_l900], RULE_1G),
    Rule(f'{CLASS_ABBR}.Rule_1H', [is_vfuk, is_l1800], RULE_1H),
    Rule(f'{CLASS_ABBR}.Rule_1I', [is_vfuk, is_l2100_10mhz], RULE_1I),
    Rule(f'{CLASS_ABBR}.Rule_1J', [is_vfuk, is_l2100_15mhz], RULE_1J),
    Rule(f'{CLASS_ABBR}.Rule_1K', [is_vfuk, is_l2600], RULE_1K)
]

RULE_1 = RuleGroup(f'{CLASS_ABBR}.Rule_1', RULES_1)

################################################################################
# RULE 2
################################################################################
RULE_2A = [Action({'prachConfIndex': 19})]
RULE_2B = [Action({'prachConfIndex': 20})]
RULE_2C = [Action({'prachConfIndex': 21})]
RULE_2D = [Action({'prachConfIndex': 19})]
RULE_2E = [Action({'prachConfIndex': 20})]
RULE_2F = [Action({'prachConfIndex': 21})]

RULES_2 = [
    Rule(f'{CLASS_ABBR}.Rule_2A', [is_tefuk, is_sector_147], RULE_2A),
    Rule(f'{CLASS_ABBR}.Rule_2B', [is_tefuk, is_sector_258], RULE_2B),
    Rule(f'{CLASS_ABBR}.Rule_2C', [is_tefuk, is_sector_369], RULE_2C),
    Rule(f'{CLASS_ABBR}.Rule_2D', [is_vfuk, is_sector_14], RULE_2D),
    Rule(f'{CLASS_ABBR}.Rule_2E', [is_vfuk, is_sector_25], RULE_2E),
    Rule(f'{CLASS_ABBR}.Rule_2F', [is_vfuk, is_sector_36], RULE_2F)
]

RULE_2 = RuleGroup(f'{CLASS_ABBR}.Rule_2', RULES_2)

################################################################################
# RULE 3
################################################################################
RULE_3A = [Action({
    'dlMimoMode':  0,
    'syncSigTxMode':  0,
    'activatedMimoTM':  '',
    'actFastMimoSwitch':  0,
    'fourLayerMimoAvSpectralEff':  '',
    'twoLayerMimoAvSpectralEff':  '',
    'dlSrbMimoMode': 1
})]
RULE_3B = [Action({
    'dlMimoMode':  40,
    'syncSigTxMode':  1,
    'activatedMimoTM':  '',
    'actFastMimoSwitch':  1,
    'fourLayerMimoAvSpectralEff':  '',
    'twoLayerMimoAvSpectralEff':  1,
    'dlSrbMimoMode': 2
})]
RULE_3C = [Action({
    'dlMimoMode':  41,
    'syncSigTxMode':  1,
    'activatedMimoTM':  4,
    'actFastMimoSwitch':  1,
    'fourLayerMimoAvSpectralEff':  '',
    'twoLayerMimoAvSpectralEff':  1,
    'dlSrbMimoMode': 2
})]
RULE_3D = [Action({
    'dlMimoMode':  43,
    'syncSigTxMode':  1,
    'activatedMimoTM':  4,
    'actFastMimoSwitch':  1,
    'fourLayerMimoAvSpectralEff':  1,
    'twoLayerMimoAvSpectralEff':  1,
    'dlSrbMimoMode': 2
})]
RULE_3E = [Action({
    'dlMimoMode':  0,
    'syncSigTxMode':  0,
    'activatedMimoTM':  '',
    'actFastMimoSwitch':  0,
    'fourLayerMimoAvSpectralEff':  '',
    'twoLayerMimoAvSpectralEff':  '',
    'dlSrbMimoMode': 1
})]
RULE_3F = [Action({
    'dlMimoMode':  40,
    'syncSigTxMode':  1,
    'activatedMimoTM':  '',
    'actFastMimoSwitch':  1,
    'fourLayerMimoAvSpectralEff':  '',
    'twoLayerMimoAvSpectralEff':  1,
    'dlSrbMimoMode': 2
})]
RULE_3G = [Action({
    'dlMimoMode':  43,
    'syncSigTxMode':  1,
    'activatedMimoTM':  4,
    'actFastMimoSwitch':  1,
    'fourLayerMimoAvSpectralEff':  1,
    'twoLayerMimoAvSpectralEff':  1,
    'dlSrbMimoMode': 2
})]

RULES_3 = [
    Rule(f'{CLASS_ABBR}.Rule_3A', [is_tefuk, is_mimo_disabled], RULE_3A),
    Rule(f'{CLASS_ABBR}.Rule_3B', [is_tefuk, is_mimo_2x2], RULE_3B),
    Rule(f'{CLASS_ABBR}.Rule_3C', [is_tefuk, is_mimo_4x2], RULE_3C),
    Rule(f'{CLASS_ABBR}.Rule_3D', [is_tefuk, is_mimo_4x4], RULE_3D),
    Rule(f'{CLASS_ABBR}.Rule_3E', [is_vfuk, is_mimo_disabled], RULE_3E),
    Rule(f'{CLASS_ABBR}.Rule_3F', [is_vfuk, is_mimo_2x2], RULE_3F),
    Rule(f'{CLASS_ABBR}.Rule_3G', [is_vfuk, is_mimo_4x4], RULE_3G)
]

RULE_3 = RuleGroup(f'{CLASS_ABBR}.Rule_3', RULES_3)

################################################################################
# RULE 4
################################################################################
RULE_4AC_1 = [Action({'prachFreqOff': 39})]
RULE_4AC_2 = [Action({'prachFreqOff': 5})]
RULE_4AC_3 = [Action({'prachFreqOff': 39})]
RULE_4BD_1 = [Action({'prachFreqOff': 14})]
RULE_4BD_2 = [Action({'prachFreqOff': 5})]
RULE_4BD_3 = [Action({'prachFreqOff': 14})]
RULE_4EI_1 = [Action({'prachFreqOff': 39})]
RULE_4EI_2 = [Action({'prachFreqOff': 5})]
RULE_4FJ_1 = [Action({'prachFreqOff': 14})]
RULE_4FJ_2 = [Action({'prachFreqOff': 5})]
RULE_4GK_1 = [Action({'prachFreqOff': 14})]
RULE_4HK_1 = [Action({'prachFreqOff': 5})]

RULES_4 = [
    Rule(f'{CLASS_ABBR}.RULE_4AC_1', [
         is_tefuk, is_not_l1800, is_sector_123], RULE_4AC_1),
    Rule(f'{CLASS_ABBR}.RULE_4AC_2', [
         is_tefuk, is_not_l1800, is_sector_456], RULE_4AC_2),
    Rule(f'{CLASS_ABBR}.RULE_4AC_3', [
         is_tefuk, is_not_l1800, is_sector_789], RULE_4AC_3),
    Rule(f'{CLASS_ABBR}.RULE_4BD_1', [
         is_tefuk, is_l1800, is_sector_123], RULE_4BD_1),
    Rule(f'{CLASS_ABBR}.RULE_4BD_2', [
         is_tefuk, is_l1800, is_sector_456], RULE_4BD_2),
    Rule(f'{CLASS_ABBR}.RULE_4BD_3', [
         is_tefuk, is_l1800, is_sector_789], RULE_4BD_3),

    Rule(f'{CLASS_ABBR}.RULE_4EI_1', [
        is_vfuk,
        is_not_l1800,
        is_not_l2100_15mhz,
        is_not_l2600,
        is_sector_123
    ], RULE_4EI_1),
    Rule(f'{CLASS_ABBR}.RULE_4EI_2', [
        is_vfuk,
        is_not_l1800,
        is_not_l2100_15mhz,
        is_not_l2600,
        is_sector_456
    ], RULE_4EI_2),

    Rule(f'{CLASS_ABBR}.RULE_4FJ_1', [
        is_vfuk,
        is_l1800,
        is_sector_123
    ], RULE_4FJ_1),
    Rule(f'{CLASS_ABBR}.RULE_4FJ_2', [
        is_vfuk,
        is_l1800,
        is_sector_456
    ], RULE_4FJ_2),

    Rule(f'{CLASS_ABBR}.RULE_4GK_1', [
        is_vfuk,
        is_l2100_15mhz,
        is_sector_123
    ], RULE_4GK_1),

    Rule(f'{CLASS_ABBR}.RULE_4HK_1', [
        is_vfuk,
        is_l2600,
        is_sector_123
    ], RULE_4HK_1),
]

RULE_4 = RuleGroup(f'{CLASS_ABBR}.Rule_4', RULES_4)

################################################################################
# RULE 5 # TODO: how to detemine carrier aggragation at NR5G node...???
################################################################################
RULE_5A = [Action({'blankedPucch': 4})]
RULE_5B = [Action({'blankedPucch': 8})]
RULE_5C = [Action({'blankedPucch': 0})]

RULES_5 = [
    Rule(f'{CLASS_ABBR}.Rule_5A', [is_dss_cell], RULE_5A),
    Rule(f'{CLASS_ABBR}.Rule_5B', [is_dss_cell], RULE_5B),
    Rule(f'{CLASS_ABBR}.Rule_5C', [is_not_dss_cell], RULE_5C)
]

RULE_5 = RuleGroup(f'{CLASS_ABBR}.Rule_5', RULES_5)

################################################################################
################################################################################

RULES = [RULE_1, RULE_2, RULE_3, RULE_4, RULE_5]

################################################################################
################################################################################


class RuleSetLNCEL_FDD(RuleSet):

    def apply(self):

        fact = Fact(self.data)

        if is_fdd.evaluate(fact):
            rules = copy.deepcopy(RULES)

            instance_pars = self.run_rules(rules, fact)

            self.parameters.update(instance_pars)

            specific_pars = {
                'rootSeqIndex': self.data.parameter_value('rsi')
            }

            self.parameters.update(specific_pars)

            dn = self.copy_dn_mask()
            dn = dn.replace('${instance}', '0')
            self.result.append({
                'dn': dn,
                'data': self.parameters
            })
