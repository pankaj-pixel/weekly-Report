import copy
import logging

import common.core.metadata as core_constants
import common.customers.tefuk.constants as constants
import common.vendors.nokia.netact as netact
from common.customers.tefuk.ciq.rssd import RadioDataItemLte
from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import (Action, Condition,
                                                        Fact, Rule, RuleGroup)
from common.customers.tefuk.design.rules.engine.conditions import (
    dual_tdd_carrier_in_lnbts, fdd_and_tdd_in_single_logical_node,
    fdd_and_tdd_not_in_single_logical_node, is_false, l800_in_lnbts,
    l1800_in_lnbts, l2300_in_lnbts, l2300_with_1x_2x_mimo, l2300_with_2x2_mimo,
    l2300_with_4x_mimo, non_l2300_in_lnbts, only_vf_cells_in_lnbts,
    single_tdd_carrier_in_lnbts, tef_l800_l900, tef_l2100_1tx_2tx_and_l800,
    tef_l2100_4tx_and_l800)

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'PSGRP'


lbpsPeriodList_1 = {
    '0': {
        'lbpsDayOfWeek': 0,
        'lbpsDuration': 1440,
        'lbpsStartTimeHour': 23,
        'lbpsStartTimeMinute': 0,
        'lbpsSuspended': 0
    },
    '1': {
        'lbpsDayOfWeek': 1,
        'lbpsDuration': 1440,
        'lbpsStartTimeHour': 23,
        'lbpsStartTimeMinute': 0,
        'lbpsSuspended': 0
    },
    '2': {
        'lbpsDayOfWeek': 2,
        'lbpsDuration': 1440,
        'lbpsStartTimeHour': 23,
        'lbpsStartTimeMinute': 0,
        'lbpsSuspended': 0
    },
    '3': {
        'lbpsDayOfWeek': 3,
        'lbpsDuration': 1440,
        'lbpsStartTimeHour': 23,
        'lbpsStartTimeMinute': 0,
        'lbpsSuspended': 0
    },
    '4': {
        'lbpsDayOfWeek': 4,
        'lbpsDuration': 1440,
        'lbpsStartTimeHour': 23,
        'lbpsStartTimeMinute': 0,
        'lbpsSuspended': 0
    },
    '5': {
        'lbpsDayOfWeek': 5,
        'lbpsDuration': 1440,
        'lbpsStartTimeHour': 23,
        'lbpsStartTimeMinute': 0,
        'lbpsSuspended': 0
    },
    '6': {
        'lbpsDayOfWeek': 6,
        'lbpsDuration': 1440,
        'lbpsStartTimeHour': 23,
        'lbpsStartTimeMinute': 0,
        'lbpsSuspended': 0
    }
}


lbpsPeriodList_2 = {
    '0': {
        'lbpsDayOfWeek': 0,
        'lbpsDuration': 420,
        'lbpsStartTimeHour': 23,
        'lbpsStartTimeMinute': 0,
        'lbpsSuspended': 0
    },
    '1': {
        'lbpsDayOfWeek': 1,
        'lbpsDuration': 420,
        'lbpsStartTimeHour': 23,
        'lbpsStartTimeMinute': 0,
        'lbpsSuspended': 0
    },
    '2': {
        'lbpsDayOfWeek': 2,
        'lbpsDuration': 420,
        'lbpsStartTimeHour': 23,
        'lbpsStartTimeMinute': 0,
        'lbpsSuspended': 0
    },
    '3': {
        'lbpsDayOfWeek': 3,
        'lbpsDuration': 420,
        'lbpsStartTimeHour': 23,
        'lbpsStartTimeMinute': 0,
        'lbpsSuspended': 0
    },
    '4': {
        'lbpsDayOfWeek': 4,
        'lbpsDuration': 420,
        'lbpsStartTimeHour': 23,
        'lbpsStartTimeMinute': 0,
        'lbpsSuspended': 0
    },
    '5': {
        'lbpsDayOfWeek': 5,
        'lbpsDuration': 420,
        'lbpsStartTimeHour': 23,
        'lbpsStartTimeMinute': 0,
        'lbpsSuspended': 0
    },
    '6': {
        'lbpsDayOfWeek': 6,
        'lbpsDuration': 420,
        'lbpsStartTimeHour': 23,
        'lbpsStartTimeMinute': 0,
        'lbpsSuspended': 0
    }
}


################################################################################
# RULE 2
################################################################################
RULE_2A = [Action({
    'lbpsLastCellRTXMinLoad': 10,
    'lbpsLastCellSOEnabled': 1,
    'lbpsMaxLoad': 15,
    'lbpsMinLoad': 10,
    'lbpsRTXCellCapOffset': 70,
    'lbpsRTXMaxLoad': 15,
    'lbpsRTXMinLoad': 10,
    'lbpsPdcchLoadOffset': 0,
    'lbpsPeriodList': lbpsPeriodList_1
})]
RULE_2B = [Action({
    'lbpsLastCellRTXMinLoad': '',
    'lbpsLastCellSOEnabled': 0,
    'lbpsMaxLoad': 15,
    'lbpsMinLoad': 10,
    'lbpsRTXCellCapOffset': '',
    'lbpsRTXMaxLoad': '',
    'lbpsRTXMinLoad': '',
    'lbpsPdcchLoadOffset': 0,
    'lbpsPeriodList': lbpsPeriodList_1
})]
RULE_2C = [Action({
    'lbpsLastCellRTXMinLoad': '',
    'lbpsLastCellSOEnabled': 0,
    'lbpsMaxLoad': 15,
    'lbpsMinLoad': 10,
    'lbpsRTXCellCapOffset': '',
    'lbpsRTXMaxLoad': '',
    'lbpsRTXMinLoad': '',
    'lbpsPdcchLoadOffset': 0,
    'lbpsPeriodList': lbpsPeriodList_1
})]
RULE_2D = [Action({
    'lbpsLastCellRTXMinLoad': '',
    'lbpsLastCellSOEnabled': 0,
    'lbpsMaxLoad': 15,
    'lbpsMinLoad': 10,
    'lbpsRTXCellCapOffset': '',
    'lbpsRTXMaxLoad': '',
    'lbpsRTXMinLoad': '',
    'lbpsPdcchLoadOffset': 0,
    'lbpsPeriodList': lbpsPeriodList_1
})]
RULE_2E = [Action({})]
RULE_2F = [Action({
    'lbpsLastCellRTXMinLoad': 5,
    'lbpsLastCellSOEnabled': 1,
    'lbpsMaxLoad': 0,
    'lbpsMinLoad': 0,
    'lbpsRTXCellCapOffset': 70,
    'lbpsRTXMaxLoad': 10,
    'lbpsRTXMinLoad': 5,
    'lbpsPdcchLoadOffset': 0,
    'lbpsPeriodList': lbpsPeriodList_1
})]
RULE_2G = [Action({
    'lbpsLastCellRTXMinLoad': 5,
    'lbpsLastCellSOEnabled': 1,
    'lbpsMaxLoad': 0,
    'lbpsMinLoad': 0,
    'lbpsRTXCellCapOffset': 70,
    'lbpsRTXMaxLoad': 10,
    'lbpsRTXMinLoad': 5,
    'lbpsPdcchLoadOffset': 0,
    'lbpsPeriodList': lbpsPeriodList_1
})]
RULE_2H = [Action({
    'lbpsLastCellRTXMinLoad': '',
    'lbpsLastCellSOEnabled': 0,
    'lbpsMaxLoad': 60,
    'lbpsMinLoad': 20,
    'lbpsRTXCellCapOffset': '',
    'lbpsRTXMaxLoad': '',
    'lbpsRTXMinLoad': '',
    'lbpsPdcchLoadOffset': 4,
    'lbpsPeriodList': lbpsPeriodList_2
})]
RULE_2I = [Action({
    'lbpsLastCellRTXMinLoad': 20,
    'lbpsLastCellSOEnabled': 1,
    'lbpsMaxLoad': 0,
    'lbpsMinLoad': 0,
    'lbpsRTXCellCapOffset': 70,
    'lbpsRTXMaxLoad': 60,
    'lbpsRTXMinLoad': 20,
    'lbpsPdcchLoadOffset': 4,
    'lbpsPeriodList': lbpsPeriodList_2
})]
RULE_2J = [Action({
    'lbpsLastCellRTXMinLoad': '',
    'lbpsLastCellSOEnabled': 0,
    'lbpsMaxLoad': 60,
    'lbpsMinLoad': 20,
    'lbpsRTXCellCapOffset': '',
    'lbpsRTXMaxLoad': '',
    'lbpsRTXMinLoad': '',
    'lbpsPdcchLoadOffset': 4,
    'lbpsPeriodList': lbpsPeriodList_2
})]

RULES_2 = [
    Rule(f'{CLASS_ABBR}.Rule_2A', [
         fdd_and_tdd_not_in_single_logical_node, tef_l2100_4tx_and_l800], RULE_2A),
    Rule(f'{CLASS_ABBR}.Rule_2B', [
         fdd_and_tdd_not_in_single_logical_node, tef_l2100_1tx_2tx_and_l800], RULE_2B),
    Rule(f'{CLASS_ABBR}.Rule_2C', [
         fdd_and_tdd_not_in_single_logical_node, tef_l2100_1tx_2tx_and_l800], RULE_2C),
    Rule(f'{CLASS_ABBR}.Rule_2D', [
         fdd_and_tdd_not_in_single_logical_node, tef_l800_l900], RULE_2D),
    Rule(f'{CLASS_ABBR}.Rule_2E', [
         fdd_and_tdd_not_in_single_logical_node, is_false], RULE_2E),
    Rule(f'{CLASS_ABBR}.Rule_2F', [
         fdd_and_tdd_not_in_single_logical_node, l2300_with_4x_mimo], RULE_2F),
    Rule(f'{CLASS_ABBR}.Rule_2G', [
         fdd_and_tdd_not_in_single_logical_node, l2300_with_1x_2x_mimo], RULE_2G),
    Rule(f'{CLASS_ABBR}.Rule_2H', [
         fdd_and_tdd_in_single_logical_node, non_l2300_in_lnbts], RULE_2H),
    Rule(f'{CLASS_ABBR}.Rule_2I', [
         fdd_and_tdd_not_in_single_logical_node, l2300_in_lnbts], RULE_2I),
    Rule(f'{CLASS_ABBR}.Rule_2J', [only_vf_cells_in_lnbts], RULE_2J)
]

RULE_2 = RuleGroup(f'{CLASS_ABBR}.Rule_1', RULES_2)

################################################################################
################################################################################

RULES = [RULE_2]

################################################################################
################################################################################

LBPSCELLSOORDER = {
    0: 100,
    2: 30,
    4: 10,
    5: 20,
    9: 40,
    6: 20,
    7: 10
}


class RuleSetPSGRP(RuleSet):

    @property
    def instance_data(self):

        def single_condition(instance, cell_ids):

            return (
                [Condition(title=f'{CLASS_ABBR}.Rule_1[{instance}]',
                           fn=lambda item, *args: True)],
                {
                    '${instance}': instance,
                    'lbpsCellList': {
                        str(index): {
                            'lnCelId': cell_id,
                            'lbpsCellSOOrder': LBPSCELLSOORDER.get(self.data.band_indicator(cell_id), 99)
                        }
                        for index, cell_id in enumerate(cell_ids)
                    }
                },
                []
            )

        def instances(base_cells):
            for cell in base_cells:
                sector = cell.sector_id

                sibling_cells = self.data.site_databuild.cells(
                    node_id=node_id, sector=sector)

                cell_ids = [cell.cell_id for cell in sibling_cells]
                psgrp_id = cell.cell_id

                yield single_condition(psgrp_id, cell_ids)

        ########################################################################
        # INSTANCE CREATION LOGIC/DATA
        ########################################################################
        node_id = self.data.site_id
        node_cells = self.data.site_databuild.cells(node_id=node_id)
        node_cells = [cell for cell in node_cells if cell.band()
                      != core_constants.L700]
        l800_cells = [cell for cell in node_cells if cell.band()
                      == core_constants.L800]

        l2300_cells = [cell for cell in node_cells if cell.band()
                       == core_constants.L2300 and cell.is_l2300_c1]

        INSTANCE_DATA = []

        if any([
            len(node_cells) > len(l800_cells),
            len(node_cells) == len(l2300_cells)
        ]):
            if l800_cells:
                INSTANCE_DATA.extend(list(instances(l800_cells)))
            else:
                INSTANCE_DATA.extend(list(instances(l2300_cells)))

        return INSTANCE_DATA

    def apply(self):

        fact = Fact(self.data)
        instance_data = copy.deepcopy(self.instance_data)
        global_rules = copy.deepcopy(RULES)
        self.multiple_instances(
            CLASS_ABBR, instance_data, fact, None, global_rules)
