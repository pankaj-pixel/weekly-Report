import copy
import logging

import common.customers.tefuk.constants as constants
from common.customers.tefuk.ciq.rssd import RadioDataItemLte
from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import (Action, Condition,
                                                        Fact, Rule, RuleGroup)
from common.customers.tefuk.design.rules.engine.conditions import (
    lnrelgnbcell_1a, lnrelgnbcell_1g)
from common.vendors.nokia.rules import lnrelgnbcell_nrcellid

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'LNRELGNBCELL'


def create_instance_rule(fact, *args):
    target_band = args[2]
    condition = all([
    ])
    return condition


################################################################################
# RULE 1
################################################################################
RULE_1A = [Action({
    'gnbIdLength': 22,
    'lteNrDualConnectAllowed': 0,
    'mcc': 234,
    'mnc': 10,
    'mncLength': 2,
    'removeAllowed': 1
})]
RULE_1G = [Action({
    'gnbIdLength': 22,
    'lteNrDualConnectAllowed': 0,
    'mcc': 234,
    'mnc': 10,
    'mncLength': 2,
    'nrStatus': 1,
    'removeAllowed': 1
})]

RULES_1 = [
    Rule(f'{CLASS_ABBR}.Rule_1A', [lnrelgnbcell_1a], RULE_1A),
    Rule(f'{CLASS_ABBR}.Rule_1G', [lnrelgnbcell_1g], RULE_1G)
]

RULE_1 = RuleGroup(f'{CLASS_ABBR}.Rule_1', RULES_1)

################################################################################
################################################################################

RULES = [RULE_1]

################################################################################
################################################################################

LNRELGNBCELL_IDS = {
    1: [*range(1, 25, 6)],
    2: [*range(2, 25, 6)],
    3: [*range(3, 25, 6)],
    4: [*range(4, 25, 6)],
    5: [*range(5, 25, 6)],
    6: [*range(6, 25, 6)],
    7: [*range(25, 37, 3)],
    8: [*range(26, 37, 3)],
    9: [*range(27, 37, 3)]
}

TARGET_LAYERS = [
    constants.LAYER_TEF_N34,
    constants.LAYER_TEF_N7,
    constants.LAYER_TEF_N21,
    constants.LAYER_TEF_N37
]

TARGET_LAYER_CELL_ID_BASE = {
    constants.LAYER_TEF_N34: 13400,
    constants.LAYER_TEF_N7: 10700,
    constants.LAYER_TEF_N21: 12100,
    constants.LAYER_TEF_N37: 13700

}


def create_instance(fact, *args):
    instance = args[2]
    item = args[3]

    sectors = item.site_databuild.sectors()
    site_sectors = [
        sector_id for sector_id in sectors if sector_id in LNRELGNBCELL_IDS
    ]
    for sector_id in site_sectors:
        for index, _instance in enumerate(LNRELGNBCELL_IDS[sector_id]):
            if instance == _instance:
                target_layer = TARGET_LAYERS[index]
                if item.has_layer(target_layer):
                    return True
    return False


class RuleSetLNRELGNBCELL(RuleSet):

    @property
    def instance_data(self):

        ########################################################################
        # INSTANCE CREATION LOGIC/DATA
        ########################################################################
        INSTANCE_DATA = [
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_[{instance}]',
                           fn=create_instance)],
                {'${instance}': instance,
                    'nrCellId': self._nr_cell_id(instance)},
                [instance, self.data]
            )
            for instance in range(1, 37)
        ]

        return INSTANCE_DATA

    def _nr_cell_id(self, instance):
        sectors = self.data.site_databuild.sectors()
        databuild_item = self.data
        site_sectors = [
            sector_id for sector_id in sectors if sector_id in LNRELGNBCELL_IDS
        ]

        for sector_id in site_sectors:
            for index, _instance in enumerate(LNRELGNBCELL_IDS[sector_id]):
                if instance == _instance:
                    target_layer = TARGET_LAYERS[index]
                    if self.data.has_layer(target_layer):
                        cell_id = TARGET_LAYER_CELL_ID_BASE[target_layer] + sector_id
                        mrbts_id = self.data.co_loc_nr_site_id
                        if mrbts_id is None:
                            raise Exception(
                                f'Cannot create LNRELGNBCELL - '
                                f'colocated NR5G MRBTS Id is NULL...'
                            )
                        nr_cell_id = lnrelgnbcell_nrcellid(mrbts_id, cell_id)
                        return f'${{CHECK THIS: {nr_cell_id}}}'
                        # return f'${{NR_CELL_ID_{target_layer.upper()}_S{sector_id}}}'
        return '${NR_CELL_ID_Nxx_Sx}'

    def apply(self):

        fact = Fact(self.data)
        instance_data = copy.deepcopy(self.instance_data)
        global_rules = copy.deepcopy(RULES)

        self.multiple_instances(
            CLASS_ABBR, instance_data, fact, None, global_rules)
