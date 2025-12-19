import copy
import logging

from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import Condition, Fact

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'CAIMLBP'


def create_instance(fact, *args):
    return True


################################################################################
# INSTANCE RULES
################################################################################
RULE_1A = {'${instance}': 0, 'earfcnDL': 6400}
RULE_1B = {'${instance}': 1, 'earfcnDL': 199}
RULE_1C = {'${instance}': 2, 'earfcnDL': 3725}
RULE_1D = {'${instance}': 3, 'earfcnDL': 1934}
RULE_1E = {'${instance}': 6, 'earfcnDL': 1228}
RULE_1F = {'${instance}': 4, 'earfcnDL': 1226}
RULE_1G = {'${instance}': 5, 'earfcnDL': 9260}

################################################################################
# INSTANCE CREATION LOGIC/DATA
################################################################################
INSTANCE_DATA = [
    (
        [Condition(title=f'{CLASS_ABBR}.Rule_1A',
                   fn=create_instance)],
        RULE_1A,
        []
    ),

    (
        [Condition(title=f'{CLASS_ABBR}.Rule_1B',
                   fn=create_instance)],
        RULE_1B,
        []
    ),

    (
        [Condition(title=f'{CLASS_ABBR}.Rule_1C',
                   fn=create_instance)],
        RULE_1C,
        []
    ),

    (
        [Condition(title=f'{CLASS_ABBR}.Rule_1D',
                   fn=create_instance)],
        RULE_1D,
        []
    ),

    (
        [Condition(title=f'{CLASS_ABBR}.Rule_1E',
                   fn=create_instance)],
        RULE_1E,
        []
    ),

    (
        [Condition(title=f'{CLASS_ABBR}.Rule_1F',
                   fn=create_instance)],
        RULE_1F,
        []
    ),

    (
        [Condition(title=f'{CLASS_ABBR}.Rule_1G',
                   fn=create_instance)],
        RULE_1G,
        []
    )
]


class RuleSetCAIMLBP(RuleSet):

    def apply(self):

        fact = Fact(self.data)
        instance_data = copy.deepcopy(INSTANCE_DATA)
        self.multiple_instances(CLASS_ABBR, instance_data, fact)
