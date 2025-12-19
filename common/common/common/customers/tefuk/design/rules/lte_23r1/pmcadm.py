import copy
import logging

from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import (Action, Fact, Rule,
                                                        RuleGroup,
                                                        update_list_template)
from common.customers.tefuk.design.rules.engine.conditions import is_true

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'PMCADM'

LOOKUP = {
    0:	'10.31.43.132',
    1:	'10.31.43.134',
    2:	'10.31.43.132',
    3:	'10.31.43.134',
    4:	'10.31.43.132',
    5:	'10.31.43.134',
    6:	'10.31.43.132',
    7:	'10.31.43.134',
    8:	'10.31.43.132',
    9:	'10.31.43.134'
}


class RuleSetPMCADM(RuleSet):

    @property
    def rules(self):
        ########################################################################
        # RULE 1
        ########################################################################
        csr = self.data.csr
        rTPmCollEntityIpAddr = LOOKUP.get(int(csr[-1]), '##ERROR##')

        RULE_1 = [
            Action(
                (
                    'rTPmCollEntity', '0',
                    {
                        'rTPmCollEntityIpAddr': rTPmCollEntityIpAddr
                    }
                ),
                fn=update_list_template
            )
        ]

        RULES_1 = [
            Rule(f'{CLASS_ABBR}.Rule_1', [is_true], RULE_1)
        ]

        RULE = RuleGroup(f'{CLASS_ABBR}.Rule_1', RULES_1)

        RULES = [RULE]

        return RULES

    def apply(self):

        fact = Fact(self.data)
        rules = copy.deepcopy(self.rules)
        self.single_instance(rules, fact, '0')
