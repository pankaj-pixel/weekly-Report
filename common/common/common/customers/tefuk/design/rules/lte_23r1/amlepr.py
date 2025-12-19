'''
Example of applying simple instance creation rules
'''
import copy
import logging

import common.core.metadata as core_constants
from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import Condition, Fact
from common.customers.tefuk.design.rules.engine.conditions import (
    is_not_rc3, is_rc3, is_tefuk, is_vfuk, is_vfuk_or_tefuk_l18_l23)

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'AMLEPR'


def create_instance_rule(fact, *args):
    target_band = args[2]
    condition = all([
        fact.band() != target_band,
        any([
            all([
                fact.is_tefuk,
                fact.band() == core_constants.L800
            ]),
            all([
                fact.is_vfuk,
                not fact.is_nbiot
            ])
        ])
    ])
    return condition


################################################################################
# INSTANCE RULES
################################################################################
RULE_1P = {'${instance}': 1, 'targetCarrierFreq': 9260}
RULE_1A = {'${instance}': 7, 'targetCarrierFreq': 3725}
RULE_1B = {'${instance}': 2, 'targetCarrierFreq': 1226}
RULE_1D = {'${instance}': 3, 'targetCarrierFreq': 199}
RULE_1F = {'${instance}': 4, 'targetCarrierFreq': 39250}
RULE_1G = {'${instance}': 5, 'targetCarrierFreq': 39448}
RULE_1H = {'${instance}': 1, 'targetCarrierFreq': 6300}
RULE_1I = {'${instance}': 5, 'targetCarrierFreq': 3624}
RULE_1J = {'${instance}': 2, 'targetCarrierFreq': 1288}
RULE_1K = {'${instance}': 3, 'targetCarrierFreq': 347}
RULE_1L = {'${instance}': 3, 'targetCarrierFreq': 323}
RULE_1M = {'${instance}': 4, 'targetCarrierFreq': 2850}
RULE_1O = {'${instance}': 0, 'targetCarrierFreq': 223}

################################################################################
# INSTANCE CREATION LOGIC/DATA
################################################################################
INSTANCE_DATA = [
    (
        [Condition(title=f'{CLASS_ABBR}.Rule_1P',
                   fn=create_instance_rule),
         is_tefuk],
        RULE_1P,
        [core_constants.L700]
    ),
    (
        [Condition(title=f'{CLASS_ABBR}.Rule_1A',
                   fn=create_instance_rule),
         is_tefuk],
        RULE_1A,
        [core_constants.L900]
    ),
    (
        [Condition(title=f'{CLASS_ABBR}.Rule_1B',
                   fn=create_instance_rule), is_tefuk],
        RULE_1B,
        [core_constants.L1800]
    ),
    (
        [Condition(title=f'{CLASS_ABBR}.Rule_1D',
                   fn=create_instance_rule), is_tefuk],
        RULE_1D,
        [core_constants.L2100]
    ),
    (
        [Condition(title=f'{CLASS_ABBR}.Rule_1F',
                   fn=create_instance_rule), is_tefuk],
        RULE_1F,
        [core_constants.L2300]
    ),
    (
        [Condition(title=f'{CLASS_ABBR}.Rule_1G',
                   fn=create_instance_rule), is_tefuk],
        RULE_1G,
        [core_constants.L2300]
    ),
    (
        [Condition(title=f'{CLASS_ABBR}.Rule_1H',
                   fn=create_instance_rule), is_vfuk],
        RULE_1H,
        [core_constants.L800]
    ),
    (
        [Condition(title=f'{CLASS_ABBR}.Rule_1I',
                   fn=create_instance_rule), is_vfuk],
        RULE_1I,
        [core_constants.L900]
    ),
    (
        [Condition(title=f'{CLASS_ABBR}.Rule_1J',
                   fn=create_instance_rule), is_vfuk],
        RULE_1J,
        [core_constants.L1800]
    ),
    (
        [Condition(title=f'{CLASS_ABBR}.Rule_1K',
                   fn=create_instance_rule),
         is_vfuk, is_not_rc3],
        RULE_1K,
        [core_constants.L2100]
    ),
    (
        [Condition(title=f'{CLASS_ABBR}.Rule_1L',
                   fn=create_instance_rule),
         is_vfuk, is_rc3],
        RULE_1L,
        [core_constants.L2100]
    ),
    (
        [Condition(title=f'{CLASS_ABBR}.Rule_1M',
                   fn=create_instance_rule),
         is_vfuk],
        RULE_1M,
        [core_constants.L2600]
    ),
    (
        [Condition(title=f'{CLASS_ABBR}.Rule_1O',
                   fn=create_instance_rule),
         is_vfuk_or_tefuk_l18_l23],
        RULE_1O,
        [core_constants.L800]
    )
]

################################################################################
################################################################################


class RuleSetAMLEPR(RuleSet):

    def apply(self):

        fact = Fact(self.data)
        instance_data = copy.deepcopy(INSTANCE_DATA)
        self.multiple_instances(CLASS_ABBR, instance_data, fact)
