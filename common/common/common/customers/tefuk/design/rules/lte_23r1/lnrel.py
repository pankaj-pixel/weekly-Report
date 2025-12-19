import copy
import logging

import common.customers.tefuk.constants as constants
from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import Condition, Fact
from common.customers.tefuk.design.rules.engine.conditions import (is_tefuk,
                                                                   is_vfuk)

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'LNREL'


def create_instance_rule_l800(fact, *args):
    item = args[2]
    return any([
        all([
            is_tefuk,
            not item.is_l800,
            item.has_layer(constants.LAYER_TEF_L8),
            False
        ]),
        all([
            is_vfuk,
            item.has_layer(constants.LAYER_VF_L8),
            not item.is_l800,
            not item.is_nbiot
        ])
    ])


def create_instance_rule_l1800(fact, *args):
    item = args[2]
    return any([
        all([
            item.is_tefuk,
            item.has_layer(constants.LAYER_TEF_L18),
            item.is_l800
        ]),
        all([
            item.is_vfuk,
            item.has_layer(constants.LAYER_VF_L18),
            not item.is_l1800,
            not item.is_nbiot
        ])
    ])


def create_instance_rule_l2100(fact, *args):
    item = args[2]
    return any([
        all([
            item.is_tefuk,
            item.has_layer(constants.LAYER_TEF_L21),
            item.is_l800
        ]),
        all([
            item.is_vfuk,
            item.has_layer(constants.LAYER_VF_L21),
            not item.is_l2100,
            not item.is_nbiot
        ])
    ])


def create_instance_rule_l23c1(fact, *args):
    item = args[2]
    return all([
        item.is_tefuk,
        item.has_layer(constants.LAYER_TEF_L23TD1),
        item.is_l800
    ])


def create_instance_rule_l23c2(fact, *args):
    item = args[2]
    return all([
        item.is_tefuk,
        item.has_layer(constants.LAYER_TEF_L23TD2),
        item.is_l800
    ])


def create_instance_rule_l26(fact, *args):
    item = args[2]
    return all([
        item.is_vfuk,
        item.has_layer(constants.LAYER_VF_L26),
        not item.is_l2600,
        not item.is_nbiot
    ])


def create_instance_rule_l9(fact, *args):
    item = args[2]
    return any([
        all([
            item.is_tefuk,
            item.has_layer(constants.LAYER_TEF_L9),
            item.is_l800
        ]),
        all([
            item.is_vfuk,
            item.has_layer(constants.LAYER_VF_L9),
            not item.is_l900,
            not item.is_nbiot
        ])
    ])


def create_instance_rule_l7(fact, *args):
    item = args[2]
    return all([
        item.is_tefuk,
        item.has_layer(constants.LAYER_TEF_L7),
        item.is_l800
    ])


class RuleSetLNREL(RuleSet):

    # TODO: which relations are created - same sector?, same band? doc is ambiguous...

    @property
    def instance_data(self):
        ########################################################################
        # INSTANCE RULES
        ########################################################################
        RULE_1A_1G_1K = {
            '${instance}': 0,
            'ecgiAdjEnbId': self._ecgiAdjEnbId(constants.EARFCN_L800),
            'ecgiLcrId': self._ecgiLcrId(constants.EARFCN_L800)
        }
        RULE_1B_1H_1L = {
            '${instance}': 2,
            'ecgiAdjEnbId': self._ecgiAdjEnbId(constants.EARFCN_L1800),
            'ecgiLcrId': self._ecgiLcrId(constants.EARFCN_L1800)
        }
        RULE_1C_1I_1M = {
            '${instance}': 4,
            'ecgiAdjEnbId': self._ecgiAdjEnbId(constants.EARFCN_L2100),
            'ecgiLcrId': self._ecgiLcrId(constants.EARFCN_L2100)
        }
        RULE_1D_1N = {
            '${instance}': 6,
            'ecgiAdjEnbId': self._ecgiAdjEnbId(constants.EARFCN_L2300C1),
            'ecgiLcrId': self._ecgiLcrId(constants.EARFCN_L2300C1)
        }
        RULE_1E_1O = {
            '${instance}': 8,
            'ecgiAdjEnbId': self._ecgiAdjEnbId(constants.EARFCN_L2300C2),
            'ecgiLcrId': self._ecgiLcrId(constants.EARFCN_L2300C2)
        }
        RULE_1J = {
            '${instance}': 10,
            'ecgiAdjEnbId': self._ecgiAdjEnbId(constants.EARFCN_L2600),
            'ecgiLcrId': self._ecgiLcrId(constants.EARFCN_L2600)
        }
        RULE_1F_1P = {
            '${instance}': 12,
            'ecgiAdjEnbId': self._ecgiAdjEnbId(constants.EARFCN_L900),
            'ecgiLcrId': self._ecgiLcrId(constants.EARFCN_L900)
        }
        RULE_1R = {
            '${instance}': 14,
            'ecgiAdjEnbId': self._ecgiAdjEnbId(constants.EARFCN_L700),
            'ecgiLcrId': self._ecgiLcrId(constants.EARFCN_L700)
        }

        INSTANCE_DATA = [
            (
                [Condition(title=f'{CLASS_ABBR}.RULE_1A_1G_1K',
                           fn=create_instance_rule_l800)],
                RULE_1A_1G_1K,
                [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.RULE_1B_1H_1L',
                           fn=create_instance_rule_l1800)],
                RULE_1B_1H_1L,
                [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.RULE_1C_1I_1M',
                           fn=create_instance_rule_l2100)],
                RULE_1C_1I_1M,
                [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.RULE_1D_1N',
                           fn=create_instance_rule_l23c1)],
                RULE_1D_1N,
                [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.RULE_1E_1O',
                           fn=create_instance_rule_l23c2)],
                RULE_1E_1O,
                [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.RULE_1J',
                           fn=create_instance_rule_l26)],
                RULE_1J,
                [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.RULE_1F_1P',
                           fn=create_instance_rule_l9)],
                RULE_1F_1P,
                [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.RULE_1R',
                           fn=create_instance_rule_l7)],
                RULE_1R,
                [self.data]
            )
        ]

        return INSTANCE_DATA

    def _ecgiAdjEnbId(self, target_carriers):
        site_databuild = self.data.site_databuild
        node_id = self.data.site_id
        _target_carriers = set(target_carriers)

        node_carriers = site_databuild.unique_carriers(node_id=node_id)
        node_intersection = _target_carriers.intersection(node_carriers)

        site_carriers = site_databuild.unique_carriers()
        site_intersection = _target_carriers.intersection(site_carriers)

        if len(node_intersection) > 0:
            return node_id
        elif len(site_intersection) > 0:
            return self.data.co_loc_site_id

        return 999999

    def _ecgiLcrId(self, target_carriers):
        site_databuild = self.data.site_databuild
        for carrier in target_carriers:
            cells = site_databuild.cells(carrier=carrier)
            for cell in cells:
                if cell.sector_indicator() == self.data.sector_indicator():
                    return cell.cell_id

        return 999

    def apply(self):

        fact = Fact(self.data)
        instance_data = copy.deepcopy(self.instance_data)
        self.multiple_instances(CLASS_ABBR, instance_data, fact)
