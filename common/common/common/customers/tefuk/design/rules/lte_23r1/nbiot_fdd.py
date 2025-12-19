import logging

from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import Fact
from common.customers.tefuk.design.rules.engine.conditions import is_nbiot

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'NBIOT_FDD'


class RuleSetNBIOT_FDD(RuleSet):

    def apply(self):
        fact = Fact(self.data)

        if is_nbiot.evaluate(fact):
            self.single_instance([], fact, 0)
