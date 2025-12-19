import copy
import logging

import common.core.metadata as core_constants
import common.customers.tefuk.constants as constants
from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import (Action, Condition,
                                                        Fact, Rule, RuleGroup)
from common.customers.tefuk.design.rules.engine.complex_conditions import (
    has_tef_sectors, has_vf_sectors)
from common.customers.tefuk.design.rules.engine.conditions import (
    fdd_and_tdd_in_single_logical_node, l2300_with_2x2_mimo)

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'ULCOMP'


def create_instance_rule(fact, *args):
    fact = Fact(fact)
    operator = args[2]
    operator_instance = args[3]
    band = args[4]
    sectors = args[5]
    single = args[6]
    condition = all([
        any([
            all([
                has_tef_sectors(fact.item, band, sectors),
                operator == constants.TEFUK
            ]),
            all([
                has_vf_sectors(fact.item, band, sectors),
                operator == constants.VFUK
            ])
        ]),
        single == fdd_and_tdd_in_single_logical_node.evaluate(
            fact) or single is None,
        operator == operator_instance
    ])
    return condition


################################################################################
# INSTANCE RULES
################################################################################
RULE_1AA_22 = {'${instance}': 22, 'ulCoMpCellList': [119, 129, 139]}
RULE_1AA_28 = {'${instance}': 28, 'ulCoMpCellList': [119, 129, 139]}

RULE_1AB_23 = {'${instance}': 23, 'ulCoMpCellList': [149, 159, 169]}
RULE_1AB_29 = {'${instance}': 29, 'ulCoMpCellList': [149, 159, 169]}

RULE_1AC_24 = {'${instance}': 24, 'ulCoMpCellList': [179, 189, 199]}
RULE_1AC_30 = {'${instance}': 30, 'ulCoMpCellList': [179, 189, 199]}

RULE_1A = {'${instance}': 0, 'ulCoMpCellList': [110, 120, 130]}
RULE_1B = {'${instance}': 1, 'ulCoMpCellList': [140, 150, 160]}
RULE_1U = {'${instance}': 18, 'ulCoMpCellList': [170, 180, 190]}
RULE_1C = {'${instance}': 14, 'ulCoMpCellList': [112, 122, 132]}
RULE_1D = {'${instance}': 15, 'ulCoMpCellList': [142, 152, 162]}
RULE_1V = {'${instance}': 19, 'ulCoMpCellList': [172, 182, 192]}
RULE_1E = {'${instance}': 2, 'ulCoMpCellList': [114, 124, 134]}
RULE_1F = {'${instance}': 3, 'ulCoMpCellList': [144, 154, 164]}
RULE_1X = {'${instance}': 20, 'ulCoMpCellList': [174, 184, 194]}
RULE_1G = {'${instance}': 4, 'ulCoMpCellList': [115, 125, 135]}
RULE_1H = {'${instance}': 5, 'ulCoMpCellList': [145, 155, 165]}
RULE_1Z = {'${instance}': 21, 'ulCoMpCellList': [175, 185, 195]}

RULE_1S_0 = {'${instance}': 0, 'ulCoMpCellList': [116, 126, 136]}
RULE_1S_22 = {'${instance}': 22, 'ulCoMpCellList': [116, 126, 136]}

RULE_1T_1 = {'${instance}': 1, 'ulCoMpCellList': [117, 127, 137]}
RULE_1T_23 = {'${instance}': 23, 'ulCoMpCellList': [117, 127, 137]}

RULE_1W_2 = {'${instance}': 2, 'ulCoMpCellList': [146, 156, 166]}
RULE_1W_24 = {'${instance}': 24, 'ulCoMpCellList': [146, 156, 166]}

RULE_1X_3 = {'${instance}': 3, 'ulCoMpCellList': [147, 157, 167]}
RULE_1X_25 = {'${instance}': 25, 'ulCoMpCellList': [147, 157, 167]}

RULE_1Y_4 = {'${instance}': 4, 'ulCoMpCellList': [176, 186, 196]}
RULE_1Y_26 = {'${instance}': 26, 'ulCoMpCellList': [176, 186, 196]}

RULE_1Z_5 = {'${instance}': 5, 'ulCoMpCellList': [177, 187, 197]}
RULE_1Z_27 = {'${instance}': 27, 'ulCoMpCellList': [177, 187, 197]}

RULE_1I = {'${instance}': 6, 'ulCoMpCellList': [10, 20, 30]}
RULE_1J = {'${instance}': 7, 'ulCoMpCellList': [40, 50, 60]}
RULE_1K = {'${instance}': 16, 'ulCoMpCellList': [12, 22, 32]}
RULE_1L = {'${instance}': 17, 'ulCoMpCellList': [42, 52, 62]}
RULE_1M = {'${instance}': 8, 'ulCoMpCellList': [14, 24, 34]}
RULE_1N = {'${instance}': 9, 'ulCoMpCellList': [44, 54, 64]}
RULE_1O = {'${instance}': 10, 'ulCoMpCellList': [15, 25, 35]}
RULE_1P = {'${instance}': 11, 'ulCoMpCellList': [45, 55, 65]}
RULE_1Q = {'${instance}': 12, 'ulCoMpCellList': [18, 28, 38]}
RULE_1R = {'${instance}': 13, 'ulCoMpCellList': [48, 58, 68]}


L2300_CELLS = set([116, 117, 126, 127, 136, 137])


def _no_ln2300_cells(item, *args):
    instance_data = args[0]
    cell_list = set(instance_data.get('ulCoMpCellList', []))
    return len(L2300_CELLS.intersection(cell_list)) == 0


def _ln2300_cells_2x2(item, *args):
    fact = Fact(item)
    instance_data = args[0]
    cell_list = set(instance_data.get('ulCoMpCellList', []))
    return all([
        len(L2300_CELLS.intersection(cell_list)) > 0,
        l2300_with_2x2_mimo.evaluate(fact)
    ])


def _ln2300_cells_not_2x2(item, *args):
    fact = Fact(item)
    instance_data = args[0]
    cell_list = set(instance_data.get('ulCoMpCellList', []))
    return all([
        len(L2300_CELLS.intersection(cell_list)) > 0,
        not l2300_with_2x2_mimo.evaluate(fact)
    ])


no_ln2300_cells = Condition(
    title='No LN2300 cells in ULCOMP list',
    fn=_no_ln2300_cells
)
ln2300_cells_2x2 = Condition(
    title='LN2300 cells with 2x2 MIMO in ULCOMP list',
    fn=_ln2300_cells_2x2
)
ln2300_cells_not_2x2 = Condition(
    title='LN2300 cells not 2x2 MIMO in ULCOMP list',
    fn=_ln2300_cells_not_2x2
)


################################################################################
# RULE 2
################################################################################
RULE_2A = [Action({
    'ulCoMpMode': ''
})]
RULE_2B = [Action({
    'a3OffsetCoMp': -30,
    'a3ReportIntervalCoMp': 640,
    'a3TimeToTriggerCoMp': 0,
    'hysA3OffsetCoMp': 0,
    'ulCoMpMode': 1
})]
RULE_2C = [Action({
    'a3OffsetCoMp': -30,
    'a3ReportIntervalCoMp': 640,
    'a3TimeToTriggerCoMp': 0,
    'hysA3OffsetCoMp': 0,
    'ulCoMpMode': 2
})]

RULES_2 = [
    Rule(f'{CLASS_ABBR}.Rule_2A', [no_ln2300_cells], RULE_2A),
    Rule(f'{CLASS_ABBR}.Rule_2B', [ln2300_cells_2x2], RULE_2B),
    Rule(f'{CLASS_ABBR}.Rule_2C', [ln2300_cells_not_2x2], RULE_2C)
]

RULE_2 = RuleGroup(f'{CLASS_ABBR}.Rule_2', RULES_2)

################################################################################
################################################################################

RULES = [RULE_2]

################################################################################
################################################################################


class RuleSetULCOMP(RuleSet):

    @property
    def instance_data(self):
        ########################################################################
        # INSTANCE CREATION LOGIC/DATA
        ########################################################################
        INSTANCE_DATA = [
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1AA_22',
                           fn=create_instance_rule)],
                RULE_1AA_22,
                [constants.TEFUK, self.template['operator'], core_constants.L700,
                    core_constants.S1toS3, False]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1AA_28',
                           fn=create_instance_rule)],
                RULE_1AA_28,
                [constants.TEFUK, self.template['operator'], core_constants.L700,
                    core_constants.S1toS3, True]
            ),

            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1AB_23',
                           fn=create_instance_rule)],
                RULE_1AB_23,
                [constants.TEFUK, self.template['operator'], core_constants.L700,
                    core_constants.S4toS6, False]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1AB_29',
                           fn=create_instance_rule)],
                RULE_1AB_29,
                [constants.TEFUK, self.template['operator'], core_constants.L700,
                    core_constants.S4toS6, True]
            ),

            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1AC_24',
                           fn=create_instance_rule)],
                RULE_1AC_24,
                [constants.TEFUK, self.template['operator'], core_constants.L700,
                    core_constants.S7toS9, False]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1AC_30',
                           fn=create_instance_rule)],
                RULE_1AC_30,
                [constants.TEFUK, self.template['operator'], core_constants.L700,
                    core_constants.S7toS9, True]
            ),

            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1A',
                           fn=create_instance_rule)],
                RULE_1A,
                [constants.TEFUK, self.template['operator'], core_constants.L800,
                    core_constants.S1toS3, None]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1B',
                           fn=create_instance_rule)],
                RULE_1B,
                [constants.TEFUK, self.template['operator'], core_constants.L800,
                    core_constants.S4toS6, None]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1C',
                           fn=create_instance_rule)],
                RULE_1C,
                [constants.TEFUK, self.template['operator'], core_constants.L800,
                    core_constants.S7toS9, None]
            ),

            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1C',
                           fn=create_instance_rule)],
                RULE_1C,
                [constants.TEFUK, self.template['operator'], core_constants.L900,
                    core_constants.S1toS3, None]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1D',
                           fn=create_instance_rule)],
                RULE_1D,
                [constants.TEFUK, self.template['operator'], core_constants.L900,
                    core_constants.S4toS6, None]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1V',
                           fn=create_instance_rule)],
                RULE_1V,
                [constants.TEFUK, self.template['operator'], core_constants.L900,
                    core_constants.S7toS9, None]
            ),

            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1E',
                           fn=create_instance_rule)],
                RULE_1E,
                [constants.TEFUK, self.template['operator'], core_constants.L1800,
                    core_constants.S1toS3, None]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1F',
                           fn=create_instance_rule)],
                RULE_1F,
                [constants.TEFUK, self.template['operator'], core_constants.L1800,
                    core_constants.S4toS6, None]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1X',
                           fn=create_instance_rule)],
                RULE_1X,
                [constants.TEFUK, self.template['operator'], core_constants.L1800,
                    core_constants.S7toS9, None]
            ),

            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1G',
                           fn=create_instance_rule)],
                RULE_1G,
                [constants.TEFUK, self.template['operator'], core_constants.L2100,
                    core_constants.S1toS3, None]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1H',
                           fn=create_instance_rule)],
                RULE_1H,
                [constants.TEFUK, self.template['operator'], core_constants.L2100,
                    core_constants.S4toS6, None]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1Z',
                           fn=create_instance_rule)],
                RULE_1Z,
                [constants.TEFUK, self.template['operator'], core_constants.L2100,
                    core_constants.S7toS9, None]
            ),

            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1S_0',
                           fn=create_instance_rule)],
                RULE_1S_0,
                [constants.TEFUK, self.template['operator'], core_constants.L2300,
                    core_constants.S1toS3, False]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1S_22',
                           fn=create_instance_rule)],
                RULE_1S_22,
                [constants.TEFUK, self.template['operator'], core_constants.L2300,
                    core_constants.S1toS3, True]
            ),

            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1T_1',
                           fn=create_instance_rule)],
                RULE_1T_1,
                [constants.TEFUK, self.template['operator'], core_constants.L2300,
                    core_constants.S1toS3, False]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1T_23',
                           fn=create_instance_rule)],
                RULE_1T_23,
                [constants.TEFUK, self.template['operator'], core_constants.L2300,
                    core_constants.S1toS3, True]
            ),

            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1W_2',
                           fn=create_instance_rule)],
                RULE_1W_2,
                [constants.TEFUK, self.template['operator'], core_constants.L2300,
                    core_constants.S4toS6, False]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1W_24',
                           fn=create_instance_rule)],
                RULE_1W_24,
                [constants.TEFUK, self.template['operator'], core_constants.L2300,
                    core_constants.S4toS6, True]
            ),

            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1X_3',
                           fn=create_instance_rule)],
                RULE_1X_3,
                [constants.TEFUK, self.template['operator'], core_constants.L2300,
                    core_constants.S4toS6, False]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1X_25',
                           fn=create_instance_rule)],
                RULE_1X_25,
                [constants.TEFUK, self.template['operator'], core_constants.L2300,
                    core_constants.S4toS6, True]
            ),

            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1Y_4',
                           fn=create_instance_rule)],
                RULE_1Y_4,
                [constants.TEFUK, self.template['operator'], core_constants.L2300,
                    core_constants.S7toS9, False]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1Y_26',
                           fn=create_instance_rule)],
                RULE_1Y_26,
                [constants.TEFUK, self.template['operator'], core_constants.L2300,
                    core_constants.S7toS9, True]
            ),

            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1Z_5',
                           fn=create_instance_rule)],
                RULE_1Z_5,
                [constants.TEFUK, self.template['operator'], core_constants.L2300,
                    core_constants.S7toS9, False]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1Z_27',
                           fn=create_instance_rule)],
                RULE_1Z_27,
                [constants.TEFUK, self.template['operator'], core_constants.L2300,
                    core_constants.S7toS9, True]
            ),

            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1I',
                           fn=create_instance_rule)],
                RULE_1I,
                [constants.VFUK, self.template['operator'], core_constants.L800,
                    core_constants.S1toS3, None]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1J',
                           fn=create_instance_rule)],
                RULE_1J,
                [constants.VFUK, self.template['operator'], core_constants.L800,
                    core_constants.S4toS6, None]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1K',
                           fn=create_instance_rule)],
                RULE_1K,
                [constants.VFUK, self.template['operator'], core_constants.L900,
                    core_constants.S1toS3, None]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1L',
                           fn=create_instance_rule)],
                RULE_1L,
                [constants.VFUK, self.template['operator'], core_constants.L900,
                    core_constants.S4toS6, None]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1MI',
                           fn=create_instance_rule)],
                RULE_1M,
                [constants.VFUK, self.template['operator'], core_constants.L1800,
                    core_constants.S1toS3, None]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1N',
                           fn=create_instance_rule)],
                RULE_1N,
                [constants.VFUK, self.template['operator'], core_constants.L1800,
                    core_constants.S4toS6, None]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1O',
                           fn=create_instance_rule)],
                RULE_1O,
                [constants.VFUK, self.template['operator'], core_constants.L2100,
                    core_constants.S1toS3, None]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1P',
                           fn=create_instance_rule)],
                RULE_1P,
                [constants.VFUK, self.template['operator'], core_constants.L2100,
                    core_constants.S4toS6, None]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1Q',
                           fn=create_instance_rule)],
                RULE_1Q,
                [constants.VFUK, self.template['operator'], core_constants.L2600,
                    core_constants.S1toS3, None]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1R',
                           fn=create_instance_rule)],
                RULE_1R,
                [constants.VFUK, self.template['operator'], core_constants.L2600,
                    core_constants.S4toS6, None]
            )
        ]

        return INSTANCE_DATA

    def apply(self):

        fact = Fact(self.data)
        instance_data = copy.deepcopy(self.instance_data)
        global_rules = copy.deepcopy(RULES)
        self.multiple_instances(
            CLASS_ABBR, instance_data, fact, None, global_rules)
