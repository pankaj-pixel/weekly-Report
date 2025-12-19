import copy
import logging

from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import Condition, Fact
from common.customers.tefuk.design.rules.engine.conditions import (
    is_tefuk, l800_in_lnbts)

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'CATMCEL'


def create_instance_rule(fact, *args):
    return True


################################################################################
# INSTANCE RULES
################################################################################
RULE_1A = {'${instance}': 0}

################################################################################
# INSTANCE CREATION LOGIC/DATA
################################################################################
INSTANCE_DATA = [
    (
        [
            Condition(title=f'{CLASS_ABBR}.Rule_1',
                      fn=create_instance_rule),
            is_tefuk,
            l800_in_lnbts
        ], RULE_1A, []
    )
]


class RuleSetCATMCEL(RuleSet):

    def apply(self):

        fact = Fact(self.data)
        instance_data = copy.deepcopy(INSTANCE_DATA)
        self.multiple_instances(CLASS_ABBR, instance_data, fact)
