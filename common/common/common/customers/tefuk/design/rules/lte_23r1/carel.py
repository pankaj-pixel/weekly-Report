import logging
from collections import deque

import common.core.metadata as core_constants
from common.customers.tefuk.design.rules.base import (RuleSet,
                                                      node_id_by_cell_id)
from common.customers.tefuk.design.rules.engine import (Action, Condition,
                                                        Fact, Rule, RuleGroup)
from common.customers.tefuk.design.rules.engine.conditions import (is_fdd,
                                                                   is_tdd,
                                                                   is_tefuk,
                                                                   is_vfuk)
from numpy import nan

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'CAREL'


def create_instance_rule(fact, *args):
    return True


def update_rule_1(fact, *args):
    target = args[0]['lcrId']
    item = args[1]
    return_value = args[0]

    site_databuild = item.site_databuild
    own_node_id = item.site_id
    own_cells = site_databuild.cells(node_id=own_node_id)

    if target in own_cells:
        return_value.update({'lnBtsId': item.site_id})
    elif target not in own_cells:
        other_node_id = node_id_by_cell_id(
            databuild_item=item, cell_id=target)
        return_value.update({'lnBtsId': other_node_id})
    return return_value


def update_rule_2(fact, *args):
    target = args[0]['lcrId']
    item = args[1]
    return_value = args[0]

    target_band = item.band(target)

    l700 = core_constants.L700
    l1800 = core_constants.L1800
    l700_l1800 = l700 + l1800

    co_sector = (item.sector_indicator() ==
                 item.sector_indicator(cell_id=target))
    scellPrio = 1 if co_sector else 2

    if all([
        item.is_fdd
    ]):
        pcellSwapAllowed = 0 if target_band & l700_l1800 > 0 else 1

        return_value.update({
            'beamformingInScellAllowed': '',
            'pcellSwapAllowed': pcellSwapAllowed,
            'scellPrio': scellPrio
        })
    elif all([
        item.is_tdd
    ]):
        return_value.update({
            'beamformingInScellAllowed': 1,
            'pcellSwapAllowed': 1,
            'scellPrio': scellPrio
        })

    logger.debug(f'pars={return_value}')
    return return_value


class RuleSetCAREL(RuleSet):
    # TODO: create matrices for other use cases than the default ones...

    TEF_FDD_DEFAULT_MATRIX = [
        [110, None, None, None, 114, 124, 134, 115, 125, 135, None, None, None],
        [120, None, None, None, 114, 124, 134, 115, 125, 135, None, None, None],
        [130, None, None, None, 114, 124, 134, 115, 125, 135, None, None, None],
        [119, None, None, None, 114, 124, 134, 115, 125, 135, None, None, None],
        [129, None, None, None, 114, 124, 134, 115, 125, 135, None, None, None],
        [139, None, None, None, 114, 124, 134, 115, 125, 135, None, None, None],
        [112, None, None, None, 114, 124, 134, 115, 125, 135, None, None, None],
        [122, None, None, None, 114, 124, 134, 115, 125, 135, None, None, None],
        [132, None, None, None, 114, 124, 134, 115, 125, 135, None, None, None],
        [114, 110, 120, 130, 119, 129, 139, 115, 125, 135, 112, 122, 132],
        [124, 110, 120, 130, 119, 129, 139, 115, 125, 135, 112, 122, 132],
        [134, 110, 120, 130, 119, 129, 139, 115, 125, 135, 112, 122, 132],
        [115, 110, 120, 130, 114, 124, 134, 119, 129, 139, 112, 122, 132],
        [125, 110, 120, 130, 114, 124, 134, 119, 129, 139, 112, 122, 132],
        [135, 110, 120, 130, 114, 124, 134, 119, 129, 139, 112, 122, 132],
        [140, None, None, None, 144, 154, 164, 145, 155, 165, None, None, None],
        [150, None, None, None, 144, 154, 164, 145, 155, 165, None, None, None],
        [160, None, None, None, 144, 154, 164, 145, 155, 165, None, None, None],
        [144, 140, 150, 160, None, None, None, 145, 155, 165, None, None, None],
        [154, 140, 150, 160, None, None, None, 145, 155, 165, None, None, None],
        [164, 140, 150, 160, None, None, None, 145, 155, 165, None, None, None],
        [145, 140, 150, 160, 144, 154, 164, None, None, None, None, None, None],
        [155, 140, 150, 160, 144, 154, 164, None, None, None, None, None, None],
        [165, 140, 150, 160, 144, 154, 164, None, None, None, None, None, None]
    ]

    VF_FDD_DEFAULT_MATRIX = [
        [10, None, None, None, 14, 24, 34, 15, 25, 35, 18, 28, 38],
        [20, None, None, None, 14, 24, 34, 15, 25, 35, 18, 28, 38],
        [30, None, None, None, 14, 24, 34, 15, 25, 35, 18, 28, 38],
        [12, None, None, None, 14, 24, 34, 15, 25, 35, 18, 28, 38],
        [22, None, None, None, 14, 24, 34, 15, 25, 35, 18, 28, 38],
        [32, None, None, None, 14, 24, 34, 15, 25, 35, 18, 28, 38],
        [14, 10, 20, 30, 12, 22, 32, 15, 25, 35, 18, 28, 38],
        [24, 10, 20, 30, 12, 22, 32, 15, 25, 35, 18, 28, 38],
        [34, 10, 20, 30, 12, 22, 32, 15, 25, 35, 18, 28, 38],
        [15, 10, 20, 30, 14, 24, 34, 12, 22, 32, 18, 28, 38],
        [25, 10, 20, 30, 14, 24, 34, 12, 22, 32, 18, 28, 38],
        [35, 10, 20, 30, 14, 24, 34, 12, 22, 32, 18, 28, 38],
        [18, 10, 20, 30, 14, 24, 34, 15, 25, 35, 12, 22, 32],
        [28, 10, 20, 30, 14, 24, 34, 15, 25, 35, 12, 22, 32],
        [38, 10, 20, 30, 14, 24, 34, 15, 25, 35, 12, 22, 32]
    ]

    TEF_TDD_DEFAULT_MATRIX = [
        [116, None, None, None, 117, 127, 137],
        [126, None, None, None, 117, 127, 137],
        [136, None, None, None, 117, 127, 137],
        [117, 116, 126, 136, None, None, None],
        [127, 116, 126, 136, None, None, None],
        [137, 116, 126, 136, None, None, None]
    ]

    def tef_fdd_instance_data(self):
        return self._instance_data(self.TEF_FDD_DEFAULT_MATRIX)

    def tef_tdd_instance_data(self):
        return self._instance_data(self.TEF_TDD_DEFAULT_MATRIX)

    def vf_fdd_instance_data(self):
        return self._instance_data(self.VF_FDD_DEFAULT_MATRIX)

    def _instance_data(self, matrix):
        for row in matrix:
            _row = deque(row)
            source_cell_id = _row.popleft()
            if self.data.cell_id == source_cell_id:
                return [
                    (
                        [Condition(title=f'{CLASS_ABBR} instance')],
                        {'${instance}': index + 1, 'lcrId': value},
                        []
                    )
                    for index, value in enumerate(_row)
                    if value is not None and self.data.cell_id == source_cell_id
                ]

    @property
    def rules(self):
        ########################################################################
        # RULE 1
        ########################################################################
        RULE_1x = [Action(self.data, fn=update_rule_1)]

        RULES_1 = [
            Rule(f'{CLASS_ABBR}.Rule_1', [Condition('LcrId')], RULE_1x)
        ]

        RULE_1 = RuleGroup(f'{CLASS_ABBR}.Rule_1', RULES_1)

        ########################################################################
        # RULE 2
        ########################################################################
        RULE_2x = [Action(self.data, fn=update_rule_2)]

        RULES_2 = [
            Rule(f'{CLASS_ABBR}.Rule_2', [Condition('LcrId')], RULE_2x)
        ]

        RULE_2 = RuleGroup(f'{CLASS_ABBR}.Rule_1', RULES_2)

        return [RULE_1, RULE_2]

    def apply(self):

        fact = Fact(self.data)

        if is_tefuk.evaluate(fact) and is_fdd.evaluate(fact):
            instance_data = self.tef_fdd_instance_data()
        elif is_tefuk.evaluate(fact) and is_tdd.evaluate(fact):
            instance_data = self.tef_tdd_instance_data()
        elif is_vfuk.evaluate(fact) and is_fdd.evaluate(fact):
            instance_data = self.vf_fdd_instance_data()

        if instance_data:
            self.multiple_instances(
                CLASS_ABBR, instance_data, fact, self.rules)
