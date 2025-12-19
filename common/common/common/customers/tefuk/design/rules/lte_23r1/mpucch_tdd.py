import logging

from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import Fact
from common.customers.tefuk.design.rules.engine.conditions import is_tdd

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'MPUCCH_TDD'


class RuleSetMPUCCH_TDD(RuleSet):

    def apply(self):
        fact = Fact(self.data)

        if is_tdd.evaluate(fact):
            self.single_instance([], fact, 0)
