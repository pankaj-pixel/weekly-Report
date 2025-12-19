import copy
import logging

from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import (Action, Fact, Rule,
                                                        RuleGroup,
                                                        update_list_template)
from common.customers.tefuk.design.rules.engine.conditions import (
    co_sited_vf_u900, co_sited_vf_u2100, is_vfuk, multiple_carriers_in_csr,
    no_co_sited_vf_u900, no_co_sited_vf_u2100, no_vf_co_sited,
    single_carrier_csr, vf_co_sited)

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'UFFIM'

################################################################################
# RULE 1
################################################################################
RULE_1A = [Action(('utrFddCarFrqL', None, {
                  'idleLBUtranFddCelResPrio': 1}), fn=update_list_template)]
RULE_1B = [Action(('utrFddCarFrqL', None, {
                  'idleLBUtranFddCelResPrio': ''}), fn=update_list_template)]

RULES_1 = [
    Rule(f'{CLASS_ABBR}.Rule_1A', [multiple_carriers_in_csr], RULE_1A),
    Rule(f'{CLASS_ABBR}.Rule_1B', [single_carrier_csr], RULE_1B)
]

RULE_1 = RuleGroup(f'{CLASS_ABBR}.Rule_1', RULES_1)

################################################################################
# RULE 2
################################################################################
RULE_2A = [Action({})]
RULE_2B = [Action({"utrFddCarFrqL": {
    "0": {
        "dlCarFrqUtra": 2938,
        "pMaxUtra": 24,
        "qQualMinUtra": -15,
        "qRxLevMinUtra": -115,
        "uCelResPrio": 2,
        "utraFrqThrH": 0,
        "utraFrqThrL": 2
    }
}
})]
RULE_2C = [Action({"utrFddCarFrqL": {
    "0": {
        "dlCarFrqUtra": 2938,
        "pMaxUtra": 24,
        "qQualMinUtra": -15,
        "qRxLevMinUtra": -115,
        "uCelResPrio": 2,
        "utraFrqThrH": 0,
        "utraFrqThrL": 2
    },
    "1": {
        "dlCarFrqUtra": 10687,
        "pMaxUtra": 24,
        "qQualMinUtra": -15,
        "qRxLevMinUtra": -115,
        "uCelResPrio": 2,
        "utraFrqThrH": 0
    }
}
})]

RULES_2 = [
    Rule(f'{CLASS_ABBR}.Rule_2A', [
         is_vfuk, no_co_sited_vf_u900, no_co_sited_vf_u2100], RULE_2A),
    Rule(f'{CLASS_ABBR}.Rule_2B', [
         is_vfuk, co_sited_vf_u900, no_co_sited_vf_u2100], RULE_2B),
    Rule(f'{CLASS_ABBR}.Rule_2C', [
         is_vfuk, co_sited_vf_u900, co_sited_vf_u2100], RULE_2C)
]

RULE_2 = RuleGroup(f'{CLASS_ABBR}.Rule_2', RULES_2)

################################################################################
################################################################################

RULES = [RULE_1]

################################################################################
################################################################################


class RuleSetUFFIM(RuleSet):

    def apply(self):
        fact = Fact(self.data)
        rules = copy.deepcopy(RULES)
        self.single_instance(rules, fact, 1)
