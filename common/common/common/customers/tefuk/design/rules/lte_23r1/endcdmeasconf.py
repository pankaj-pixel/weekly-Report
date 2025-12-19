import copy
import logging

from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import Fact
from common.customers.tefuk.design.rules.engine.conditions import (
    co_sited_nr700, co_sited_nr3400, co_sited_nr3700, co_sited_nr3700_40mhz,
    co_sited_nr3700_80mhz, no_co_sited_nr700, no_co_sited_nr3400,
    no_co_sited_nr3700)

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'ENDCDMEASCONF'


################################################################################
# INSTANCE RULES
################################################################################
RULE_1A_0 = {
    '${instance}': 0,
    'carrierFreqNrCell': 634656,
    'ssbSubcarrierSpacing': 30,
    'b1ThresholdNrRsrp': 36,
    'b1TimeToTriggerRsrp': 160,
    'b1NrBeamThreshRsrp': 36,
    'freqBandIndicatorNrL': {
        '0': {
            'priority': 0,
            'freqBandIndicatorNR': 78
        }
    }
}
RULE_1A_2 = {
    '${instance}': 2,
    'carrierFreqNrCell': 634656,
    'ssbSubcarrierSpacing': 30,
    'b1ThresholdNrRsrp': 36,
    'b1TimeToTriggerRsrp': 160,
    'b1NrBeamThreshRsrp': 36,
    'freqBandIndicatorNrL': {
        '0': {
            'priority': 0,
            'freqBandIndicatorNR': 78
        }
    }
}
RULE_1B_5 = {
    '${instance}': 5,
    'carrierFreqNrCell': 651936,
    'ssbSubcarrierSpacing': 30,
    'b1ThresholdNrRsrp': 36,
    'b1TimeToTriggerRsrp': 160,
    'b1NrBeamThreshRsrp': 36,
    'freqBandIndicatorNrL': {
        '0': {
            'priority': 0,
            'freqBandIndicatorNR': 78
        }
    }
}
RULE_1B_0 = {
    '${instance}': 0,
    'carrierFreqNrCell': 651936,
    'ssbSubcarrierSpacing': 30,
    'b1ThresholdNrRsrp': 36,
    'b1TimeToTriggerRsrp': 160,
    'b1NrBeamThreshRsrp': 36,
    'freqBandIndicatorNrL': {
        '0': {
            'priority': 0,
            'freqBandIndicatorNR': 78
        }
    }
}
RULE_1E_4 = {
    '${instance}': 4,
    'carrierFreqNrCell': 650592,
    'ssbSubcarrierSpacing': 30,
    'b1ThresholdNrRsrp': 33,
    'b1TimeToTriggerRsrp': 160,
    'b1NrBeamThreshRsrp': 33,
    'freqBandIndicatorNrL': {
        '0': {
            'priority': 0,
            'freqBandIndicatorNR': 78
        }
    }
}
RULE_1E_0 = {
    '${instance}': 0,
    'carrierFreqNrCell': 650592,
    'ssbSubcarrierSpacing': 30,
    'b1ThresholdNrRsrp': 33,
    'b1TimeToTriggerRsrp': 160,
    'b1NrBeamThreshRsrp': 33,
    'freqBandIndicatorNrL': {
        '0': {
            'priority': 0,
            'freqBandIndicatorNR': 78
        }
    }
}
RULE_1C_3 = {
    '${instance}': 3,
    'carrierFreqNrCell': 152690,
    'ssbSubcarrierSpacing': 15,
    'b1ThresholdNrRsrp': 30,
    'b1TimeToTriggerRsrp': 160,
    'b1NrBeamThreshRsrp': 30,
    'freqBandIndicatorNrL': {
        '0': {
            'priority': 0,
            'freqBandIndicatorNR': 28
        }
    }
}
RULE_1C_1 = {
    '${instance}': 1,
    'carrierFreqNrCell': 152690,
    'ssbSubcarrierSpacing': 15,
    'b1ThresholdNrRsrp': 30,
    'b1TimeToTriggerRsrp': 160,
    'b1NrBeamThreshRsrp': 30,
    'freqBandIndicatorNrL': {
        '0': {
            'priority': 0,
            'freqBandIndicatorNR': 28
        }
    }
}
RULE_1C_0 = {
    '${instance}': 0,
    'carrierFreqNrCell': 152690,
    'ssbSubcarrierSpacing': 15,
    'b1ThresholdNrRsrp': 30,
    'b1TimeToTriggerRsrp': 160,
    'b1NrBeamThreshRsrp': 30,
    'freqBandIndicatorNrL': {
        '0': {
            'priority': 0,
            'freqBandIndicatorNR': 28
        }
    }
}

################################################################################
# INSTANCE CREATION LOGIC/DATA
################################################################################
INSTANCE_DATA = [
    # NR400
    (
        [co_sited_nr3400, no_co_sited_nr700, no_co_sited_nr3700],
        RULE_1A_0,
        []
    ),
    (
        [co_sited_nr3700_40mhz, no_co_sited_nr3400, no_co_sited_nr700],
        RULE_1A_2,
        []
    ),
    (
        [co_sited_nr3700_80mhz, no_co_sited_nr3400, no_co_sited_nr700],
        RULE_1A_2,
        []
    ),
    (
        [co_sited_nr700, no_co_sited_nr3400, no_co_sited_nr3700],
        RULE_1A_2,
        []
    ),
    (
        [co_sited_nr3400, co_sited_nr700, no_co_sited_nr3700],
        RULE_1A_0,
        []
    ),
    (
        [co_sited_nr700, co_sited_nr3700, no_co_sited_nr3400],
        RULE_1A_2,
        []
    ),

    # NR3700 40MHz
    (
        [co_sited_nr3400, no_co_sited_nr700, no_co_sited_nr3700],
        RULE_1B_5,
        []
    ),
    (
        [co_sited_nr3700_40mhz, no_co_sited_nr3400, no_co_sited_nr700],
        RULE_1B_0,
        []
    ),
    (
        [co_sited_nr3700_80mhz, no_co_sited_nr3400, no_co_sited_nr700],
        RULE_1B_5,
        []
    ),
    (
        [co_sited_nr700, no_co_sited_nr3400, no_co_sited_nr3700],
        RULE_1B_5,
        []
    ),
    (
        [co_sited_nr3400, co_sited_nr700, no_co_sited_nr3700],
        RULE_1B_5,
        []
    ),
    (
        [co_sited_nr700, co_sited_nr3700_40mhz, no_co_sited_nr3400],
        RULE_1B_0,
        []
    ),
    (
        [co_sited_nr700, co_sited_nr3700_80mhz, no_co_sited_nr3400],
        RULE_1B_5,
        []
    ),

    # NR3700 80MHz
    (
        [co_sited_nr3400, no_co_sited_nr700, no_co_sited_nr3700],
        RULE_1E_4,
        []
    ),
    (
        [co_sited_nr3700_40mhz, no_co_sited_nr3400, no_co_sited_nr700],
        RULE_1E_4,
        []
    ),
    (
        [co_sited_nr3700_80mhz, no_co_sited_nr3400, no_co_sited_nr700],
        RULE_1E_0,
        []
    ),
    (
        [co_sited_nr700, no_co_sited_nr3400, no_co_sited_nr3700],
        RULE_1E_4,
        []
    ),
    (
        [co_sited_nr3400, co_sited_nr700, no_co_sited_nr3700],
        RULE_1E_4,
        []
    ),
    (
        [co_sited_nr700, co_sited_nr3700_40mhz, no_co_sited_nr3400],
        RULE_1E_4,
        []
    ),
    (
        [co_sited_nr700, co_sited_nr3700_80mhz, no_co_sited_nr3400],
        RULE_1E_0,
        []
    ),

    # NR700
    (
        [co_sited_nr3400, no_co_sited_nr700, no_co_sited_nr3700],
        RULE_1C_3,
        []
    ),
    (
        [co_sited_nr3700_40mhz, no_co_sited_nr3400, no_co_sited_nr700],
        RULE_1C_3,
        []
    ),
    (
        [co_sited_nr3700_80mhz, no_co_sited_nr3400, no_co_sited_nr700],
        RULE_1C_3,
        []
    ),
    (
        [co_sited_nr700, no_co_sited_nr3400, no_co_sited_nr3700],
        RULE_1C_0,
        []
    ),
    (
        [co_sited_nr3400, co_sited_nr700, no_co_sited_nr3700],
        RULE_1C_1,
        []
    ),
    (
        [co_sited_nr700, co_sited_nr3700_40mhz, no_co_sited_nr3400],
        RULE_1C_1,
        []
    ),
    (
        [co_sited_nr700, co_sited_nr3700_80mhz, no_co_sited_nr3400],
        RULE_1C_1,
        []
    )
]


class RuleSetENDCDMEASCONF(RuleSet):

    def apply(self):
        fact = Fact(self.data)
        instance_data = copy.deepcopy(INSTANCE_DATA)
        self.multiple_instances(CLASS_ABBR, instance_data, fact)
