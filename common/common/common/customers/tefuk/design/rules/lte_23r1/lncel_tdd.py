import copy
import logging

from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import (Action, Fact, Rule,
                                                        RuleGroup)
from common.customers.tefuk.design.rules.engine.conditions import (
    any_cell_has_5g_anchor, dual_tdd_carrier_in_lnbts, is_l2300, is_l2300_c1,
    is_l2300_c2, is_mimo_2x2, is_mimo_4x4, is_mimo_8x8, is_not_mimo_8x8,
    is_sector_147, is_sector_258, is_sector_369, is_tdd, is_tefuk,
    no_cell_has_5g_anchor, single_tdd_carrier_in_lnbts)

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'LNCEL_TDD'

################################################################################
# RULE 1
################################################################################
RULE_1A = [Action({'earfcn': 39250})]
RULE_1B = [Action({'earfcn': 39448})]

RULES_1 = [
    Rule(f'{CLASS_ABBR}.Rule_1A', [is_tefuk, is_l2300_c1], RULE_1A),
    Rule(f'{CLASS_ABBR}.Rule_1B', [is_tefuk, is_l2300_c2], RULE_1B)
]

RULE_1 = RuleGroup(f'{CLASS_ABBR}.Rule_1', RULES_1)

################################################################################
# RULE 2
################################################################################
RULE_2A = [Action({'prachFreqOff': 12, 'prachConfIndex': 3})]
RULE_2B = [Action({'prachFreqOff': 12, 'prachConfIndex': 4})]
RULE_2C = [Action({'prachFreqOff': 82, 'prachConfIndex': 3})]


RULES_2 = [
    Rule(f'{CLASS_ABBR}.Rule_2A', [is_sector_147], RULE_2A),
    Rule(f'{CLASS_ABBR}.Rule_2B', [is_sector_258], RULE_2B),
    Rule(f'{CLASS_ABBR}.Rule_2C', [is_sector_369], RULE_2C)
]

RULE_2 = RuleGroup(f'{CLASS_ABBR}.Rule_2', RULES_2)

################################################################################
# RULE 3
################################################################################
RULE_3A = [Action({
    'dlMimoMode': 41,
    'activatedMimoTM': 4,
    'fourLayerMimoAvSpectralEff': 1,
    'actTmSwitch': 0,
    'actDlMuMimo': 0,
    'actUlMuMimo': 0,
    'dlSectorBeamformingMode': '',
    'dlSectorBFWeightProfName': '',
    'bfWeightAgingCoeff': ''
})]
RULE_3B = [Action({
    'dlMimoMode': 40,
    'activatedMimoTM': '',
    'fourLayerMimoAvSpectralEff': '',
    'actTmSwitch': 0,
    'actDlMuMimo': 0,
    'actUlMuMimo': 0,
    'dlSectorBeamformingMode': '',
    'dlSectorBFWeightProfName': '',
    'bfWeightAgingCoeff': ''
})]
RULE_3C = [Action({
    'dlMimoMode': 43,
    'activatedMimoTM': 4,
    'fourLayerMimoAvSpectralEff': 1,
    'actTmSwitch': 0,
    'actDlMuMimo': 0,
    'actUlMuMimo': 0,
    'dlSectorBeamformingMode': '',
    'dlSectorBFWeightProfName': '',
    'bfWeightAgingCoeff': ''
})]
RULE_3D = [Action({
    'dlMimoMode': 60,
    'activatedMimoTM': '',
    'fourLayerMimoAvSpectralEff': '',
    'actTmSwitch': 1,
    'actDlMuMimo': 1,
    'actUlMuMimo': 1,
    'dlSectorBeamformingMode': 0,
    'dlSectorBFWeightProfName': 40,
    'bfWeightAgingCoeff': 1
})]


RULES_3 = [
    Rule(f'{CLASS_ABBR}.Rule_3A', [single_tdd_carrier_in_lnbts], RULE_3A),
    Rule(f'{CLASS_ABBR}.Rule_3B', [
         dual_tdd_carrier_in_lnbts, is_mimo_2x2], RULE_3B),
    Rule(f'{CLASS_ABBR}.Rule_3C', [
         dual_tdd_carrier_in_lnbts, is_mimo_4x4], RULE_3C),
    Rule(f'{CLASS_ABBR}.Rule_3D', [is_l2300, is_mimo_8x8], RULE_3D)
]

RULE_3 = RuleGroup(f'{CLASS_ABBR}.Rule_3', RULES_3)

################################################################################
# RULE 4
################################################################################
RULE_4A = [Action({
    'srsDlMimoModeDepConf': {
        '0': {
            'beamformingType': 0,
            'srsBandwidth': 3,
            'srsUePeriodicity': 4,
        }
    }
})]
RULE_4B = [Action({
    'srsDlMimoModeDepConf': {
        '0': {
            'beamformingType': 0,
            'srsBandwidth': 3,
            'srsUePeriodicity': 5,
        },
        '1': {
            'beamformingType': 1,
            'srsBandwidth': 3,
            'srsUePeriodicity': 5,
        }
    }
})]
RULE_4C = [Action({
    'srsDlMimoModeDepConf': {
        '1': {
            'beamformingType': 1,
            'srsBandwidth': 3,
            'srsUePeriodicity': 5,
        }
    }
})]

RULES_4 = [
    Rule(f'{CLASS_ABBR}.Rule_4A', [is_not_mimo_8x8], RULE_4A),
    Rule(f'{CLASS_ABBR}.Rule_4B', [is_mimo_8x8], RULE_4B)
]

RULE_4 = RuleGroup(f'{CLASS_ABBR}.Rule_4', RULES_4)

################################################################################
# RULE 5
################################################################################
RULE_5A = [Action({})]
RULE_5B = [Action({
    'dlMuMimoParSet': {
        '0': {
            'actDlMuGainMax': 1,
            'dlAdaptMuLayerScaleFactor': 12,
            'dlAdaptResUtilizeRatioCoeff': 1,
            'dlMuMimoCorrThd': 30,
            'dlMuMimoCqiThd': 30,
            'spectrumEffThd': 10,
            'dlMuBfIcMethodH': 2,
            'dlMuBfIcMethodV': 0
        }
    }
})]

RULES_5 = [
    Rule(f'{CLASS_ABBR}.Rule_5A', [is_l2300, is_not_mimo_8x8], RULE_5A),
    Rule(f'{CLASS_ABBR}.Rule_5B', [is_l2300, is_mimo_8x8], RULE_5B)
]

RULE_5 = RuleGroup(f'{CLASS_ABBR}.Rule_5', RULES_5)

################################################################################
# RULE 6
################################################################################
RULE_6A = [Action({})]
RULE_6B = [Action({
    'ulMuMimoParaSet': {
        '0': {
            'ulMuMimoOrthThreshold': 2,
            'ulMuMimoPRBDiffThreshold': 3,
            'ulMuMimoSinrThreshold': 5,
            'ulMuBfIcMethodH': 0,
            'ulMuBfIcMethodV': 0
        }
    }
})]

RULES_6 = [
    Rule(f'{CLASS_ABBR}.Rule_6A', [is_l2300, is_not_mimo_8x8], RULE_6A),
    Rule(f'{CLASS_ABBR}.Rule_6B', [is_l2300, is_mimo_8x8], RULE_6B)
]

RULE_6 = RuleGroup(f'{CLASS_ABBR}.Rule_6', RULES_6)

################################################################################
# RULE 7
################################################################################
RULE_7A = [Action({})]
RULE_7B = [Action({
    'antCablingMappingConfig': {
        '0': {
            'rruPort1AntId': 1,
            'rruPort2AntId': 2,
            'rruPort3AntId': 3,
            'rruPort4AntId': 4,
            'rruPort5AntId': 5,
            'rruPort6AntId': 6,
            'rruPort7AntId': 7,
            'rruPort8AntId': 8
        }
    }
})]

RULES_7 = [
    Rule(f'{CLASS_ABBR}.Rule_7A', [is_l2300, is_not_mimo_8x8], RULE_7A),
    Rule(f'{CLASS_ABBR}.Rule_7B', [is_l2300, is_mimo_8x8], RULE_7B)
]

RULE_7 = RuleGroup(f'{CLASS_ABBR}.Rule_7', RULES_7)

################################################################################
# RULE 9
################################################################################
RULE_9A = [Action({'measGapPattern': ''})]
RULE_9B = [Action({'measGapPattern': 0})]

RULES_9 = [
    Rule(f'{CLASS_ABBR}.Rule_9A', [no_cell_has_5g_anchor], RULE_9A),
    Rule(f'{CLASS_ABBR}.Rule_9B', [any_cell_has_5g_anchor], RULE_9B)
]

RULE_9 = RuleGroup(f'{CLASS_ABBR}.Rule_9', RULES_9)

################################################################################
################################################################################

RULES = [RULE_1, RULE_2, RULE_3, RULE_4, RULE_5, RULE_6, RULE_7, RULE_9]

################################################################################
################################################################################


class RuleSetLNCEL_TDD(RuleSet):

    def apply(self):
        fact = Fact(self.data)

        if is_tdd.evaluate(fact):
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
