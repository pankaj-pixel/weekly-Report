import copy
import logging

from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import Condition, Fact
from common.customers.tefuk.design.rules.engine.conditions import (is_tefuk,
                                                                   is_vfuk)

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'BBPOOLALLOC'


def create_instance_rule(fact, *args):
    item = args[2]
    return item.is_airscale


################################################################################
# INSTANCE RULES
################################################################################
RULE_1A = {'${instance}': 0}
RULE_1B = {'${instance}': 0}


class RuleSetBBPOOLALLOC(RuleSet):

    @property
    def instance_data(self):
        ########################################################################
        # INSTANCE CREATION LOGIC/DATA
        ########################################################################
        INSTANCE_DATA = [
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1A',
                           fn=create_instance_rule),
                 is_tefuk],
                RULE_1A,
                [self.data]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1B',
                           fn=create_instance_rule),
                 is_vfuk],
                RULE_1B,
                [self.data]
            )
        ]

        return INSTANCE_DATA

    def apply(self):

        fact = Fact(self.data)
        instance_data = copy.deepcopy(self.instance_data)
        self.multiple_instances(CLASS_ABBR, instance_data, fact)
