import copy
import logging

import common.customers.tefuk.constants as constants
from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import (Action, Condition,
                                                        Fact, Rule, RuleGroup)
from common.customers.tefuk.design.rules.engine.conditions import (
    any_cell_has_5g_anchor, instance_condition, is_l2300, is_not_l2300,
    is_tefuk, more_than_one_tef_carrier_in_csr, no_cell_has_5g_anchor,
    one_tef_carrier_in_csr)

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'IRFIM'


def create_instance_a(fact, *args):
    item = args[2]
    return all([
        item.is_tefuk,
        not item.is_l800,
        any([
            item.has_layer(constants.LAYER_TEF_L8),
            item.is_macro_cell,
            all([
                item.is_airscale,
                item.is_small_cell
            ])
        ])
    ])


def create_instance_b(fact, *args):
    item = args[2]
    return all([
        item.is_tefuk,
        not item.is_l900,
        not all([
                item.is_l1800,
                item.is_small_cell,
                item.is_airscale
                ]),
        item.has_layer(constants.LAYER_TEF_L9)
    ])


def create_instance_c(fact, *args):
    item = args[2]
    return all([
        item.is_tefuk,
        not item.is_l1800,
        not item.is_l2100,
        not item.is_l2300,
        item.has_layer(constants.LAYER_TEF_L18)
    ])


def create_instance_d(fact, *args):
    item = args[2]
    return all([
        item.is_tefuk,
        item.is_macro_cell,
        not all([
                item.is_l1800,
                item.is_small_cell,
                item.is_airscale
                ])
    ])


def create_instance_e(fact, *args):
    item = args[2]
    return all([
        item.is_tefuk,
        any([
            item.is_macro_cell,
            all([
                item.is_airscale,
                item.is_small_cell
            ])
        ])
    ])


def create_instance_f(fact, *args):
    item = args[2]
    return all([
        item.is_tefuk,
        not item.is_l2100,
        any([
            item.has_layer(constants.LAYER_TEF_L21),
            item.is_l800
        ])
    ])


def create_instance_g(fact, *args):
    item = args[2]
    return all([
        item.is_tefuk,
        not item.is_l2300_c1,
        item.has_layer(constants.LAYER_TEF_L23TD1)
    ])


def create_instance_h(fact, *args):
    item = args[2]
    return all([
        item.is_tefuk,
        not item.is_l2300_c2,
        item.has_layer(constants.LAYER_TEF_L23TD2)
    ])


def create_instance_p(fact, *args):
    item = args[2]
    return all([
        item.is_tefuk,
        not item.is_l2600,
        item.has_layer(constants.LAYER_TEF_L26TD)
    ])


def create_instance_o(fact, *args):
    item = args[2]
    return all([
        item.is_tefuk,
        not item.is_l700,
        item.has_layer(constants.LAYER_TEF_L7)
    ])


def create_instance_i(fact, *args):
    item = args[2]
    return all([
        item.is_vfuk,
        not item.is_l800,
        item.has_layer(constants.LAYER_TEF_L8)
    ])


def create_instance_n(fact, *args):
    item = args[2]
    return all([
        item.is_vfuk,
        not item.is_l900,
        item.has_layer(constants.LAYER_TEF_L9)
    ])


def create_instance_j(fact, *args):
    item = args[2]
    return all([
        item.is_vfuk,
        not item.is_l1800,
        item.has_layer(constants.LAYER_TEF_L18)
    ])


def create_instance_k(fact, *args):
    item = args[2]
    return any([
        all([
            item.is_vfuk,
            not item.is_l2100,
            item.has_layer(constants.LAYER_TEF_L21)
        ]),
        all([
            item.is_vfuk,
            item.is_l800,
            item.ems != constants.EMS_NOK3
        ]),
        all([
            item.is_vfuk,
            item.is_l1800,
            item.ems != constants.EMS_NOK3
        ])
    ])


def create_instance_l(fact, *args):
    item = args[2]
    return any([
        all([
            item.is_vfuk,
            not item.is_l2100,
            item.has_layer(constants.LAYER_TEF_L21)
        ]),
        all([
            item.is_vfuk,
            item.is_l800,
            item.ems == constants.EMS_NOK3
        ]),
        all([
            item.is_vfuk,
            item.is_l1800,
            item.ems == constants.EMS_NOK3
        ])
    ])


def create_instance_m(fact, *args):
    item = args[2]
    return all([
        item.is_vfuk,
        not item.is_l2600
    ])


################################################################################
# RULE 3
################################################################################
RULE_3A = [Action({'interTResEut': 1})]
RULE_3B = [Action({'interTResEut': 3})]

RULES_3 = [
    Rule(f'{CLASS_ABBR}.Rule_3A', [is_l2300], RULE_3A),
    Rule(f'{CLASS_ABBR}.Rule_3B', [is_not_l2300], RULE_3B)
]

RULE_3 = RuleGroup(f'{CLASS_ABBR}.Rule_1_LGCY', RULES_3)

################################################################################
################################################################################

RULES = [RULE_3]

################################################################################
################################################################################


class RuleSetIRFIM(RuleSet):

    # TODO: fine tune the instance creation rules.  doc is ambiguous and cannot
    #       determine e.g. co-loc xxMHz cells from databuild...???
    # revisit matrix from v68A

    @property
    def instance_data(self):

        ########################################################################
        # INSTANCE RULES
        ########################################################################
        RULE_1A = {
            '${instance}': 1,
            'dlCarFrqEut':	6400,
            'eutCelResPrio': 3,
            'measBdw': 3,
            'qRxLevMinInterF': -124,
            'incMonExSel': 0,
            'reducedMeasPerformance': 0
        }
        RULE_1B = {
            '${instance}': 2,
            'dlCarFrqEut':	3725,
            'eutCelResPrio': 4,
            'measBdw': 3,
            'qRxLevMinInterF': -124,
            'incMonExSel': 0,
            'reducedMeasPerformance': 0
        }
        RULE_1C = {
            '${instance}': 3,
            'dlCarFrqEut':	1226,
            'eutCelResPrio': 2,
            'measBdw': 2,
            'qRxLevMinInterF': -124,
            'incMonExSel': 0,
            'reducedMeasPerformance': 0
        }
        RULE_1D = {
            '${instance}': 6,
            'dlCarFrqEut':	1228,
            'eutCelResPrio': 6,
            'measBdw': 2,
            'qRxLevMinInterF': -124,
            'incMonExSel': 0,
            'reducedMeasPerformance': 0
        }
        RULE_1E = {
            '${instance}': 4,
            'dlCarFrqEut':	1934,
            'eutCelResPrio': 7,
            'measBdw': 1,
            'qRxLevMinInterF': -110,
            'incMonExSel': 0,
            'reducedMeasPerformance': 0
        }
        RULE_1F = {
            '${instance}': 5,
            'dlCarFrqEut':	199,
            'eutCelResPrio': 5,
            'measBdw': 3,
            'qRxLevMinInterF': -124,
            'incMonExSel': 0,
            'reducedMeasPerformance': 0
        }
        RULE_1G = {
            '${instance}': 7,
            'dlCarFrqEut':	39250,
            'eutCelResPrio': 6 if not self.data.is_l2300 else 5,
            'measBdw': 5,
            'qRxLevMinInterF': -124,
            'incMonExSel': 0,
            'reducedMeasPerformance': 0
        }
        RULE_1H = {
            '${instance}': 8,
            'dlCarFrqEut':	39448,
            'eutCelResPrio': 6 if not self.data.is_l2300 else 5,
            'measBdw': 5,
            'qRxLevMinInterF': -124,
            'incMonExSel': 0,
            'reducedMeasPerformance': 0
        }
        RULE_1O = {
            '${instance}': 9,
            'dlCarFrqEut':	9260,
            'eutCelResPrio': 4,
            'measBdw': 3,
            'qRxLevMinInterF': -124,
            'incMonExSel': 0,
            'reducedMeasPerformance': 0
        }
        RULE_1P = {
            '${instance}': 10,
            'dlCarFrqEut':	38100,
            'eutCelResPrio': 6,
            'measBdw': 5,
            'qRxLevMinInterF': -124,
            'incMonExSel': 0,
            'reducedMeasPerformance': 0
        }
        RULE_1I = {
            '${instance}': 1,
            'dlCarFrqEut':	6300,
            'eutCelResPrio': 4,
            'measBdw': 3,
            'qRxLevMinInterF': -124,
            'interFrqThrH': 8
        }
        RULE_1N = {
            '${instance}': 2,
            'dlCarFrqEut':	3624,
            'eutCelResPrio': 4,
            'measBdw': 3,
            'qRxLevMinInterF': -124,
            'interFrqThrH': 8
        }
        RULE_1J = {
            '${instance}': 3,
            'dlCarFrqEut':	1288,
            'eutCelResPrio': 3,
            'measBdw': 2,
            'qRxLevMinInterF': -120,
            'interFrqThrH': 8
        }
        RULE_1K_1KK = {
            '${instance}': 4,
            'dlCarFrqEut':	347,
            'eutCelResPrio': 5,
            'measBdw': 3,
            'qRxLevMinInterF': -124
        }
        RULE_1L_1LL = {
            '${instance}': 7,
            'dlCarFrqEut':	323,
            'eutCelResPrio': 5,
            'measBdw': 4,
            'qRxLevMinInterF': -124
        }
        RULE_1M = {
            '${instance}': 5,
            'dlCarFrqEut':	2850,
            'eutCelResPrio': 6,
            'measBdw': 5,
            'qRxLevMinInterF': -124
        }

        ########################################################################
        # INSTANCE CREATION LOGIC/DATA
        ########################################################################
        INSTANCE_DATA = [
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1A',
                           fn=create_instance_a)],
                RULE_1A,
                [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1B',
                           fn=create_instance_b)],
                RULE_1B,
                [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1C',
                           fn=create_instance_c)],
                RULE_1C,
                [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1D',
                           fn=create_instance_d)],
                RULE_1D,
                [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1E',
                           fn=create_instance_e)],
                RULE_1E,
                [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1F',
                           fn=create_instance_f)],
                RULE_1F,
                [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1G',
                           fn=create_instance_g)],
                RULE_1G,
                [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1H',
                           fn=create_instance_h)],
                RULE_1H,
                [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1O',
                           fn=create_instance_o)],
                RULE_1O,
                [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1P',
                           fn=create_instance_p)],
                RULE_1P,
                [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1I',
                           fn=create_instance_i)],
                RULE_1I,
                [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1N',
                           fn=create_instance_n)],
                RULE_1N,
                [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1J',
                           fn=create_instance_j)],
                RULE_1J,
                [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1K_1KK',
                           fn=create_instance_k)],
                RULE_1K_1KK,
                [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1L_1LL',
                           fn=create_instance_l)],
                RULE_1L_1LL,
                [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1M',
                           fn=create_instance_m)],
                RULE_1M,
                [self.data]
            )
        ]

        return INSTANCE_DATA

    @property
    def instance_rules_single_carrier(self):
        ########################################################################
        # INSTANCE PARAMETER RULES
        ########################################################################
        RULE_2x = [Action({
            'idleLBEutCelResPrio': '',
            'idleLBEutCelResWeight': ''
        })]

        RULES_2 = [
            Rule(f'{CLASS_ABBR}.Rule_2[{index}]', [
                instance_condition(index)
            ], RULE_2x)
            for index in range(1, 11)
        ]

        RULE_2 = RuleGroup(f'{CLASS_ABBR}.Rule_2', RULES_2)

        RULES = [RULE_2]

        return RULES

    @property
    def instance_rules_multiple_carriers(self):
        ########################################################################
        # INSTANCE PARAMETER RULES
        ########################################################################
        RULE_2A = [Action({
            'idleLBEutCelResPrio': 15,
            'idleLBEutCelResWeight': 50
        })]
        RULE_2B = [Action({
            'idleLBEutCelResPrio': 15,
            'idleLBEutCelResWeight': 50
        })]
        RULE_2C = [Action({
            'idleLBEutCelResPrio': 10,
            'idleLBEutCelResWeight': 50
        })]
        RULE_2D = [Action({
            'idleLBEutCelResPrio': 25,
            'idleLBEutCelResWeight': 50
        })]
        RULE_2E = [Action({
            'idleLBEutCelResPrio': 30,
            'idleLBEutCelResWeight': ''
        })]
        RULE_2F = [Action({
            'idleLBEutCelResPrio': 20,
            'idleLBEutCelResWeight': 100
        })]
        RULE_2G = [Action({
            'idleLBEutCelResPrio': 25,
            'idleLBEutCelResWeight': 100
        })]
        RULE_2H = [Action({
            'idleLBEutCelResPrio': 25,
            'idleLBEutCelResWeight': 100
        })]
        RULE_2I = [Action({
            'idleLBEutCelResPrio': 15,
            'idleLBEutCelResWeight': 50
        })]
        RULE_2J = [Action({
            'idleLBEutCelResPrio': 20,
            'idleLBEutCelResWeight': 100
        })]

        RULES_2 = [
            Rule(f'{CLASS_ABBR}.Rule_2A', [instance_condition(1)], RULE_2A),
            Rule(f'{CLASS_ABBR}.Rule_2B', [instance_condition(2)], RULE_2B),
            Rule(f'{CLASS_ABBR}.Rule_2C', [instance_condition(3)], RULE_2C),
            Rule(f'{CLASS_ABBR}.Rule_2D', [instance_condition(4)], RULE_2D),
            Rule(f'{CLASS_ABBR}.Rule_2E', [instance_condition(5)], RULE_2E),
            Rule(f'{CLASS_ABBR}.Rule_2F', [instance_condition(6)], RULE_2F),
            Rule(f'{CLASS_ABBR}.Rule_2G', [instance_condition(7)], RULE_2G),
            Rule(f'{CLASS_ABBR}.Rule_2H', [instance_condition(8)], RULE_2H),
            Rule(f'{CLASS_ABBR}.Rule_2I', [instance_condition(9)], RULE_2I),
            Rule(f'{CLASS_ABBR}.Rule_2J', [instance_condition(10)], RULE_2J)
        ]

        RULE_2 = RuleGroup(f'{CLASS_ABBR}.Rule_2', RULES_2)

        RULES = [RULE_2]

        return RULES

    @property
    def instance_rules_no_nr5g(self):
        ########################################################################
        # INSTANCE PARAMETER RULES
        ########################################################################
        RULE_4x = [Action({
            'idleLBEutCelResPrioEnDc': '',
            'idleLBEutCelResWeightEnDc': ''
        })]

        RULES_4 = [
            Rule(f'{CLASS_ABBR}.Rule_4[{index}]', [
                instance_condition(index)
            ], RULE_4x)
            for index in range(1, 11)
        ]

        RULE_4 = RuleGroup(f'{CLASS_ABBR}.Rule_4', RULES_4)

        RULES = [RULE_4]

        return RULES

    @property
    def instance_rules_nr5g(self):
        ########################################################################
        # INSTANCE PARAMETER RULES
        ########################################################################
        RULE_4A = [Action({
            'idleLBEutCelResPrioEnDc': 25,
            'idleLBEutCelResWeightEnDc': ''
        })]
        RULE_4B = [Action({
            'idleLBEutCelResPrioEnDc': 20,
            'idleLBEutCelResWeightEnDc': ''
        })]
        RULE_4C = [Action({
            'idleLBEutCelResPrioEnDc': 15,
            'idleLBEutCelResWeightEnDc': ''
        })]
        RULE_4D = [Action({
            'idleLBEutCelResPrioEnDc': 30,
            'idleLBEutCelResWeightEnDc': ''
        })]
        RULE_4E = [Action({
            'idleLBEutCelResPrioEnDc': '',
            'idleLBEutCelResWeightEnDc': 100
        })]
        RULE_4F = [Action({
            'idleLBEutCelResPrioEnDc': 30,
            'idleLBEutCelResWeightEnDc': ''
        })]
        RULE_4G = [Action({
            'idleLBEutCelResPrioEnDc': 10,
            'idleLBEutCelResWeightEnDc': ''
        })]
        RULE_4H = [Action({
            'idleLBEutCelResPrioEnDc': 10,
            'idleLBEutCelResWeightEnDc': ''
        })]
        RULE_4I = [Action({
            'idleLBEutCelResPrioEnDc': 20,
            'idleLBEutCelResWeightEnDc': ''
        })]
        RULE_4J = [Action({
            'idleLBEutCelResPrioEnDc': '',
            'idleLBEutCelResWeightEnDc': ''
        })]

        RULES_4 = [
            Rule(f'{CLASS_ABBR}.Rule_4A', [instance_condition(1)], RULE_4A),
            Rule(f'{CLASS_ABBR}.Rule_4B', [instance_condition(2)], RULE_4B),
            Rule(f'{CLASS_ABBR}.Rule_4C', [instance_condition(3)], RULE_4C),
            Rule(f'{CLASS_ABBR}.Rule_4D', [instance_condition(4)], RULE_4D),
            Rule(f'{CLASS_ABBR}.Rule_4E', [instance_condition(5)], RULE_4E),
            Rule(f'{CLASS_ABBR}.Rule_4F', [instance_condition(6)], RULE_4F),
            Rule(f'{CLASS_ABBR}.Rule_4G', [instance_condition(7)], RULE_4G),
            Rule(f'{CLASS_ABBR}.Rule_4H', [instance_condition(8)], RULE_4H),
            Rule(f'{CLASS_ABBR}.Rule_4I', [instance_condition(9)], RULE_4I),
            Rule(f'{CLASS_ABBR}.Rule_4J', [instance_condition(10)], RULE_4J)
        ]

        RULE_4 = RuleGroup(f'{CLASS_ABBR}.Rule_4', RULES_4)

        RULES = [RULE_4]

        return RULES

    def apply(self):

        fact = Fact(self.data)
        instance_data = copy.deepcopy(self.instance_data)
        global_rules = copy.deepcopy(RULES)

        if is_tefuk.evaluate(fact) and no_cell_has_5g_anchor.evaluate(fact):
            rules1 = copy.deepcopy(self.instance_rules_no_nr5g)
        elif is_tefuk.evaluate(fact) and any_cell_has_5g_anchor.evaluate(fact):
            rules1 = copy.deepcopy(self.instance_rules_nr5g)
        else:
            rules1 = []

        if is_tefuk.evaluate(fact) and one_tef_carrier_in_csr.evaluate(fact):
            rules2 = copy.deepcopy(self.instance_rules_single_carrier)
        elif all([
            is_tefuk.evaluate(fact),
            more_than_one_tef_carrier_in_csr.evaluate(fact)
        ]):
            rules2 = copy.deepcopy(self.instance_rules_multiple_carriers)
        else:
            rules2 = []

        rules = [*rules1, *rules2]

        if not rules:
            rules = None

        self.multiple_instances(
            CLASS_ABBR, instance_data, fact, rules, global_rules)
