import copy
import logging

from common.customers.tefuk.constants import VFUK
from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import (Action, Fact, Rule,
                                                        RuleGroup)
from common.customers.tefuk.design.rules.engine.conditions import (
    co_sited_vf_nr5g, is_true, vf_cells_in_lnbts)

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'NRMEASPR'


class RuleSetNRMEASPR(RuleSet):
    @property
    def rules(self):
        ########################################################################
        # RULE
        ########################################################################
        node_id = self.data.site_id
        cell_ids = self.data.site_databuild.cell_ids(
            node_id=node_id, operator=VFUK)

        RULE_X = [Action({
            'cellList': [cell_id for idx, cell_id in enumerate(cell_ids)]
        })]

        RULES_X = [
            Rule(f'{CLASS_ABBR}.Rule_1A', [is_true], RULE_X)
        ]

        RULE = RuleGroup(f'{CLASS_ABBR}.Rule_1', RULES_X)

        RULES = [RULE]

        return RULES

    def apply(self):
        fact = Fact(self.data)

        if all([
            vf_cells_in_lnbts.evaluate(fact),
            co_sited_vf_nr5g.evaluate(fact)
        ]):
            rules = copy.deepcopy(self.rules)
            self.single_instance(rules, fact, '0')
