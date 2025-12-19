import logging

from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import Fact
from common.customers.tefuk.design.rules.engine.conditions import \
    any_tdd_cells_in_node

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'LNBTS_TDD'


class RuleSetLNBTS_TDD(RuleSet):

    def apply(self):
        fact = Fact(self.data)

        if any_tdd_cells_in_node.evaluate(fact):
            self.single_instance([], fact, 0)
