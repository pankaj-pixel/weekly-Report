import logging

from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import Fact
from common.customers.tefuk.design.rules.engine.conditions import \
    co_sited_tef_l900

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'IFGDPR'


class RuleSetIFGDPR(RuleSet):
    # TODO: test with databuild tht has L900

    def apply(self):
        fact = Fact(self.data)

        if co_sited_tef_l900.evaluate(fact):
            self.single_instance([], fact, 1)
