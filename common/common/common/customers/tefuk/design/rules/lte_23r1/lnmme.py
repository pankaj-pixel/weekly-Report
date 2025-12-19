import copy
import logging
import re

from common.customers.tefuk.constants import TEFUK, VFUK
from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import Condition, Fact

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'LNMME'


def create_instance(fact, *args):
    item = args[2]
    operator = args[3]
    operator_template = args[4]
    site_id = item.site_id
    operators = item.site_databuild.operators(node_id=site_id)
    if operator_template == operator and operator & operators > 0:
        return True
    return False


################################################################################
# INSTANCE RULES
################################################################################
RULE_0 = {
    '${instance}': 0,
    'mmeName': 'pcbas-mme-1',
    'ipAddrPrim': '10.136.136.1',
    'ipAddrSec': '10.136.136.2',
    'mmeRatSupport': 1
}
RULE_1 = {
    '${instance}': 1,
    'mmeName': 'pcncx-vmme-1',
    'ipAddrPrim': '10.136.136.33',
    'ipAddrSec': '10.136.136.34',
    'mmeRatSupport': 1
}
RULE_2 = {
    '${instance}': 2,
    'mmeName': 'pcell-vmme-1',
    'ipAddrPrim': '10.136.136.65',
    'ipAddrSec': '10.136.136.66',
    'mmeRatSupport': 1
}
RULE_3 = {
    '${instance}': 3,
    'mmeName': 'pchlw-mme-1',
    'ipAddrPrim': '10.136.136.97',
    'ipAddrSec': '10.136.136.98',
    'mmeRatSupport': 1
}
RULE_4 = {
    '${instance}': 4,
    'mmeName': 'pcyat-vmme-1',
    'ipAddrPrim': '10.136.136.161',
    'ipAddrSec': '10.136.136.162',
    'mmeRatSupport': 1
}
RULE_5 = {
    '${instance}': 5,
    'mmeName': 'pcrcn-vmme-1',
    'ipAddrPrim': '10.136.136.129',
    'ipAddrSec': '10.136.136.130',
    'mmeRatSupport': 1
}
RULE_6 = {
    '${instance}': 6,
    'mmeName': 'pcntm-mme-1',
    'ipAddrPrim': '10.136.136.193',
    'ipAddrSec': '10.136.136.194',
    'mmeRatSupport': 1
}
RULE_7 = {
    '${instance}': 7,
    'mmeName': 'pcglb-mme-1',
    'ipAddrPrim': '10.129.106.50',
    'ipAddrSec': '',
    'mmeRatSupport': 1
}
RULE_16 = {
    '${instance}': 16,
    'mmeName': 'cPCCGR02',
    'ipAddrPrim': '10.136.136.1',
    'ipAddrSec': '',
    'mmeRatSupport': 1
}
RULE_17 = {
    '${instance}': 17,
    'mmeName': 'Cpccbk02',
    'ipAddrPrim': '10.129.109.18',
    'ipAddrSec': '',
    'mmeRatSupport': 1
}
RULE_18 = {
    '${instance}': 18,
    'mmeName': 'cPCCGR01',
    'ipAddrPrim': '10.129.70.2',
    'ipAddrSec': '',
    'mmeRatSupport': 1
}
RULE_19 = {
    '${instance}': 19,
    'mmeName': 'cPCCBK01',
    'ipAddrPrim': '10.129.73.238',
    'ipAddrSec': '',
    'mmeRatSupport': 1
}
RULE_24 = {
    '${instance}': 24,
    'mmeName': 'mme-service',
    'ipAddrPrim': '10.200.230.1',
    'ipAddrSec': '',
    'mmeRatSupport': 1
}
RULE_25 = {
    '${instance}': 25,
    'mmeName': 'mme-service',
    'ipAddrPrim': '10.200.241.129',
    'ipAddrSec': '',
    'mmeRatSupport': 1
}
RULE_26 = {
    '${instance}': 26,
    'mmeName': 'mme-service',
    'ipAddrPrim': '10.200.241.1',
    'ipAddrSec': '',
    'mmeRatSupport': 1
}
RULE_27 = {
    '${instance}': 27,
    'mmeName': 'mme-service',
    'ipAddrPrim': '10.200.242.129',
    'ipAddrSec': '',
    'mmeRatSupport': 1
}
RULE_28 = {
    '${instance}': 28,
    'mmeName': 'mme-service',
    'ipAddrPrim': '10.200.243.1',
    'ipAddrSec': '',
    'mmeRatSupport': 1
}
RULE_29 = {
    '${instance}': 29,
    'mmeName': 'mme-service',
    'ipAddrPrim': '10.200.243.129',
    'ipAddrSec': '',
    'mmeRatSupport': 1
}
RULE_30 = {
    '${instance}': 30,
    'mmeName': 'mme-service',
    'ipAddrPrim': '10.200.232.161',
    'ipAddrSec': '',
    'mmeRatSupport': 1
}
RULE_31 = {
    '${instance}': 31,
    'mmeName': 'mme-service',
    'ipAddrPrim': '10.128.24.1',
    'ipAddrSec': '',
    'mmeRatSupport': 1
}


class RuleSetLNMME(RuleSet):
    # TODO: this is not properly defined in the radio design or trs design
    # could it be in the undisclosed 'core' design...??
    # causes issues when VF present....

    @property
    def instance_data(self):
        ########################################################################
        # INSTANCE CREATION LOGIC/DATA
        ########################################################################
        INSTANCE_DATA = [
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_0',
                           fn=create_instance)],
                RULE_0,
                [self.data, TEFUK, self.template['operator']]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1',
                           fn=create_instance)],
                RULE_1,
                [self.data, TEFUK, self.template['operator']]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_2',
                           fn=create_instance)],
                RULE_2,
                [self.data, TEFUK, self.template['operator']]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_3',
                           fn=create_instance)],
                RULE_3,
                [self.data, TEFUK, self.template['operator']]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_4',
                           fn=create_instance)],
                RULE_4,
                [self.data, TEFUK, self.template['operator']]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_5',
                           fn=create_instance)],
                RULE_5,
                [self.data, TEFUK, self.template['operator']]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_6',
                           fn=create_instance)],
                RULE_6,
                [self.data, TEFUK, self.template['operator']]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_7',
                           fn=create_instance)],
                RULE_7,
                [self.data, TEFUK, self.template['operator']]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_16',
                           fn=create_instance)],
                RULE_16,
                [self.data, VFUK, self.template['operator']]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_17',
                           fn=create_instance)],
                RULE_17,
                [self.data, VFUK, self.template['operator']]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_18',
                           fn=create_instance)],
                RULE_18,
                [self.data, VFUK, self.template['operator']]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_19',
                           fn=create_instance)],
                RULE_19,
                [self.data, VFUK, self.template['operator']]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_24',
                           fn=create_instance)],
                RULE_24,
                [self.data, VFUK, self.template['operator']]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_25',
                           fn=create_instance)],
                RULE_25,
                [self.data, VFUK, self.template['operator']]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_26',
                           fn=create_instance)],
                RULE_26,
                [self.data, VFUK, self.template['operator']]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_27',
                           fn=create_instance)],
                RULE_27,
                [self.data, VFUK, self.template['operator']]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_28',
                           fn=create_instance)],
                RULE_28,
                [self.data, VFUK, self.template['operator']]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_29',
                           fn=create_instance)],
                RULE_29,
                [self.data, VFUK, self.template['operator']]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_30',
                           fn=create_instance)],
                RULE_30,
                [self.data, VFUK, self.template['operator']]
            ),
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_31',
                           fn=create_instance)],
                RULE_31,
                [self.data, VFUK, self.template['operator']]
            )
        ]

        return INSTANCE_DATA

    def apply(self):
        fact = Fact(self.data)
        instance_data = copy.deepcopy(self.instance_data)
        self.multiple_instances(CLASS_ABBR, instance_data, fact)
