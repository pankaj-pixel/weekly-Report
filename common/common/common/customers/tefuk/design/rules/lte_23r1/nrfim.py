import copy
import logging

import common.core.metadata as core_constants
from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import Action, Condition, Fact
from common.customers.tefuk.design.rules.engine.conditions import (
    co_sited_nr5g_standalone, is_tefuk)

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'NRFIM'


def create_instance_rule(fact, *args):
    return True


################################################################################
# INSTANCE RULES
################################################################################
RULE_1 = {
    '${instance}': 0,
    'nrCarFrqL': {
        '0': {
            'deriveSsbIndexNr': 1,
            'dlCarFrqNr': 634656,
            'idleLBNrCelResPref': '',
            'idleLBNrCelResPrio': '',
            'idleLBNrCelResWeight': '',
            'nrCelResPrio': 6,
            'nrCelResSubPrio': 2,
            'nrFrqQThrHigh': '',
            'nrFrqQThrLow': '',
            'nrFrqThrH': 10,
            'nrFrqThrL': 6,
            'nrMultiBandInfo1': 78,
            'nrMultiBandInfo2': '',
            'nrMultiBandInfo3': '',
            'nrMultiBandInfoSul1': '',
            'nrMultiBandInfoSul2': '',
            'nrRsrp': '',
            'nrRsrq': '',
            'nrSinr': '',
            'nrSsRssiMeasEndSymbol': '',
            'nrSsRssiMeasSlots0to31': '',
            'nrSsRssiMeasSlots32to63': '',
            'nrSsRssiMeasSlots64to79': '',
            'numSsbToAverageNr': '',
            'pMaxNr': 23,
            'qQualMinNr': -20,
            'qRxLevMinNr': -124,
            'qRxLevMinSulNr': '',
            'ssbMtcDurationNr': 2,
            'ssbMtcOffsetNr': 0,
            'ssbMtcPeriodicityNr': 2,
            'ssbScsNr': 30
        },
        '1': {
            'deriveSsbIndexNr': 1,
            'dlCarFrqNr': 651936,
            'idleLBNrCelResPref': '',
            'idleLBNrCelResPrio': '',
            'idleLBNrCelResWeight': '',
            'nrCelResPrio': 6,
            'nrCelResSubPrio': 2,
            'nrFrqQThrHigh': '',
            'nrFrqQThrLow': '',
            'nrFrqThrH': 10,
            'nrFrqThrL': 6,
            'nrMultiBandInfo1': 78,
            'nrMultiBandInfo2': '',
            'nrMultiBandInfo3': '',
            'nrMultiBandInfoSul1': '',
            'nrMultiBandInfoSul2': '',
            'nrRsrp': '',
            'nrRsrq': '',
            'nrSinr': '',
            'nrSsRssiMeasEndSymbol': '',
            'nrSsRssiMeasSlots0to31': '',
            'nrSsRssiMeasSlots32to63': '',
            'nrSsRssiMeasSlots64to79': '',
            'numSsbToAverageNr': '',
            'pMaxNr': 23,
            'qQualMinNr': -20,
            'qRxLevMinNr': -124,
            'qRxLevMinSulNr': '',
            'ssbMtcDurationNr': 2,
            'ssbMtcOffsetNr': 0,
            'ssbMtcPeriodicityNr': 2,
            'ssbScsNr': 30
        },
        '2': {
            'deriveSsbIndexNr': 1,
            'dlCarFrqNr': 650592,
            'idleLBNrCelResPref': '',
            'idleLBNrCelResPrio': '',
            'idleLBNrCelResWeight': '',
            'nrCelResPrio': 6,
            'nrCelResSubPrio': 2,
            'nrFrqQThrHigh': '',
            'nrFrqQThrLow': '',
            'nrFrqThrH': 10,
            'nrFrqThrL': 6,
            'nrMultiBandInfo1': 78,
            'nrMultiBandInfo2': '',
            'nrMultiBandInfo3': '',
            'nrMultiBandInfoSul1': '',
            'nrMultiBandInfoSul2': '',
            'nrRsrp': '',
            'nrRsrq': '',
            'nrSinr': '',
            'nrSsRssiMeasEndSymbol': '',
            'nrSsRssiMeasSlots0to31': '',
            'nrSsRssiMeasSlots32to63': '',
            'nrSsRssiMeasSlots64to79': '',
            'numSsbToAverageNr': '',
            'pMaxNr': 23,
            'qQualMinNr': -20,
            'qRxLevMinNr': -126,
            'qRxLevMinSulNr': '',
            'ssbMtcDurationNr': 2,
            'ssbMtcOffsetNr': 0,
            'ssbMtcPeriodicityNr': 2,
            'ssbScsNr': 30
        },
        '3': {
            'deriveSsbIndexNr': 1,
            'dlCarFrqNr': 152690,
            'idleLBNrCelResPref': '',
            'idleLBNrCelResPrio': '',
            'idleLBNrCelResWeight': '',
            'nrCelResPrio': 6,
            'nrCelResSubPrio': 1,
            'nrFrqQThrHigh': '',
            'nrFrqQThrLow': '',
            'nrFrqThrH': 10,
            'nrFrqThrL': 6,
            'nrMultiBandInfo1': 28,
            'nrMultiBandInfo2': '',
            'nrMultiBandInfo3': '',
            'nrMultiBandInfoSul1': '',
            'nrMultiBandInfoSul2': '',
            'nrRsrp': '',
            'nrRsrq': '',
            'nrSinr': '',
            'nrSsRssiMeasEndSymbol': '',
            'nrSsRssiMeasSlots0to31': '',
            'nrSsRssiMeasSlots32to63': '',
            'nrSsRssiMeasSlots64to79': '',
            'numSsbToAverageNr': '',
            'pMaxNr': 23,
            'qQualMinNr': -20,
            'qRxLevMinNr': -130,
            'qRxLevMinSulNr': '',
            'ssbMtcDurationNr': 2,
            'ssbMtcOffsetNr': 0,
            'ssbMtcPeriodicityNr': 2,
            'ssbScsNr': 15
        }
    }
}

################################################################################
# INSTANCE CREATION LOGIC/DATA
################################################################################
INSTANCE_DATA = [([is_tefuk, co_sited_nr5g_standalone],RULE_1, [] )]

################################################################################
################################################################################


class RuleSetNRFIM(RuleSet):

    def apply(self):

        fact = Fact(self.data)
        instance_data = copy.deepcopy(INSTANCE_DATA)
        self.multiple_instances(CLASS_ABBR, instance_data, fact)
