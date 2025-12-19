import copy
import logging

from common.customers.tefuk.constants import TEFUK
from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import (Action, Fact, Rule,
                                                        RuleGroup)
from common.customers.tefuk.design.rules.engine.conditions import (
    co_sited_tef_nr5g, is_false, is_tefuk, no_co_sited_tef_nr5g,
    only_tdd_in_lnbts)

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)


CLASS_ABBR = 'NRDCDPR'


class RuleSetNRDCDPR(RuleSet):

    # TODO: verify this rule is applied correctly...?!?
    @property
    def rules(self):
        ########################################################################
        # RULE 1
        ########################################################################
        node_id = self.data.site_id
        cell_ids = self.data.site_databuild.cell_ids(
            node_id=node_id, operator=TEFUK)

        RULE_1A = [Action({})]
        RULE_1B = [Action({
            'dynTriggerLteNrDcConfList': {
                str(idx): {
                    'actB1NrBeamMeas': 1,
                    'lcrId': cell_id,
                    'method': 10
                }
                for idx, cell_id in enumerate(cell_ids)
            }
        })]
        RULE_1C = [Action({})]

        RULES_1 = [
            Rule(f'{CLASS_ABBR}.Rule_1A', [is_tefuk, is_false], RULE_1A),
            Rule(f'{CLASS_ABBR}.Rule_1B', [
                 is_tefuk, co_sited_tef_nr5g], RULE_1B),
            Rule(f'{CLASS_ABBR}.Rule_1C', [
                 is_tefuk, only_tdd_in_lnbts, no_co_sited_tef_nr5g], RULE_1C)
        ]

        RULE_1 = RuleGroup(f'{CLASS_ABBR}.Rule_1', RULES_1)

        RULES = [RULE_1]

        return RULES

    def apply(self):
        fact = Fact(self.data)
        rules = copy.deepcopy(self.rules)
        self.single_instance(rules, fact, '0')
