import copy
import logging

from common.customers.tefuk.constants import VFUK
from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import (Action, Fact, Rule,
                                                        RuleGroup)
from common.customers.tefuk.design.rules.engine.conditions import \
    vf_cells_in_lnbts

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)


CLASS_ABBR = 'NRDCPR'


class RuleSetNRDCPR(RuleSet):

    # TODO: VF 5G...?

    @property
    def rules(self):
        ########################################################################
        # RULE 1
        ########################################################################
        node_id = self.data.site_id
        cell_ids = self.data.site_databuild.cell_ids(
            node_id=node_id, operator=VFUK)

        RULE_X = [Action({
            'dynTriggerLteNrDcConfList': {
                str(idx): {
                    'actB1NrBeamMeas': 0,
                    'lcrId': cell_id,
                    'method': 10
                }
                for idx, cell_id in enumerate(cell_ids)
            }
        })]

        RULES_X = [
            Rule(f'{CLASS_ABBR}.Rule_X', [], RULE_X)
        ]

        RULE_X = RuleGroup(f'{CLASS_ABBR}.Rule_X', RULES_X)

        RULES = [RULE_X]

        return RULES

    def apply(self):
        fact = Fact(self.data)

        if vf_cells_in_lnbts.evaluate(fact):
            rules = copy.deepcopy(self.rules)
            self.single_instance(rules, fact, '0')
