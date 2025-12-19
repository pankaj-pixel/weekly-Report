import logging

from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import Fact
from common.customers.tefuk.design.rules.engine.conditions import \
    non_l2300_in_lnbts

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'LNSENB'


class RuleSetLNSENB(RuleSet):

    def apply(self):
        fact = Fact(self.data)
        if non_l2300_in_lnbts.evaluate(fact):
            self.single_instance([], fact, '0')
