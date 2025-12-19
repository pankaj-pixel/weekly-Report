import copy
import logging

from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import Condition, Fact
from common.customers.tefuk.design.rules.engine.conditions import (
    is_not_rc3, is_rc3, is_tefuk, is_vfuk, is_vfuk_or_tefuk_l18_l23)

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'PMQAP'


################################################################################
# INSTANCE CREATION LOGIC/DATA
################################################################################
INSTANCE_DATA = [
    (
        [Condition(title=f'{CLASS_ABBR}.Rule_1[{instance}]',
                   fn=lambda item, *args: True)],
        {'${instance}': instance, 'cfgPRI': instance, 'cfgQCIRange': instance},
        []
    ) for instance in range(1, 10)
]


class RuleSetPMQAP(RuleSet):

    def apply(self):

        fact = Fact(self.data)
        instance_data = copy.deepcopy(INSTANCE_DATA)
        self.multiple_instances(CLASS_ABBR, instance_data, fact)
