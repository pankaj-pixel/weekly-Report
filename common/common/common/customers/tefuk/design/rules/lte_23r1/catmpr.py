
import logging

from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import Fact
from common.customers.tefuk.design.rules.engine.conditions import \
    tef_l800_in_lnbts

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'CATMPR'


class RuleSetCATMPR(RuleSet):

    def apply(self):
        fact = Fact(self.data)

        if tef_l800_in_lnbts.evaluate(fact):
            self.single_instance([], fact, 0)
