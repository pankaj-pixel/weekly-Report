import logging

from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import Fact
from common.customers.tefuk.design.rules.engine.conditions import is_not_nbiot

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'LNRELG'


class RuleSetLNRELG(RuleSet):

    def apply(self):
        fact = Fact(self.data)

        if is_not_nbiot.evaluate(fact):
            self.single_instance([], fact, 0)
