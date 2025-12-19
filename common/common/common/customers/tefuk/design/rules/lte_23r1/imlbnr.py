import copy
import logging
import re

from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import (Action, Condition,
                                                        Fact, Rule, RuleGroup,
                                                        update_list_template)

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'IMLBNR'


def create_instance_rule(fact, *args):
    return True


################################################################################
# INSTANCE RULES
################################################################################
RULE_1A_CREATE = {'${instance}': 0}
RULE_1B_CREATE = {'${instance}': 1}

################################################################################
# INSTANCE CREATION LOGIC/DATA
################################################################################
INSTANCE_DATA = [
    ([Condition(title=f'{CLASS_ABBR}.Rule_1A')], RULE_1A_CREATE, []),
    ([Condition(title=f'{CLASS_ABBR}.Rule_1B')], RULE_1B_CREATE, [])
]

################################################################################
# PARAMETER RULES
################################################################################
RULE_1A = [
    Action(('nrcellConfigL', '0', {'band': 28}), fn=update_list_template)]
RULE_1B = [
    Action(('nrcellConfigL', '0', {'band': 78}), fn=update_list_template)]

RULES_1 = [
    Rule(f'{CLASS_ABBR}.Rule_1A', [
        Condition('Instance 0', fn=lambda item, *args: item == 0)
    ], RULE_1A),

    Rule(f'{CLASS_ABBR}.Rule_1B', [
        Condition('Instance 1', fn=lambda item, *args: item == 1)
    ], RULE_1B)
]

RULE_1 = RuleGroup(f'{CLASS_ABBR}.Rule_1', RULES_1)

################################################################################
################################################################################

RULES = [RULE_1]

################################################################################
################################################################################


class RuleSetIMLBNR(RuleSet):

    def apply(self):
        fact = Fact(self.data)
        instance_data = copy.deepcopy(INSTANCE_DATA)
        rules = copy.deepcopy(RULES)
        self.multiple_instances(CLASS_ABBR, instance_data, fact, rules)

        result = []

        for _imlbnr in self.result:
            for caimlbp_instance in range(0, 7):
                imlbnr = copy.deepcopy(_imlbnr)
                imlbnr['dn'] = imlbnr['dn'].replace(
                    '${caimlbpId}', str(caimlbp_instance))
                result.append(imlbnr)

        self.result = result
