import logging

from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import Fact
from common.customers.tefuk.design.rules.engine.conditions import (
    is_nbiot, vf_cells_in_lnbts)

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'NBIOTPR'


class RuleSetNBIOTPR(RuleSet):

    def apply(self):
        fact = Fact(self.data)
        if vf_cells_in_lnbts.evaluate(fact) and is_nbiot.evaluate(fact):
            self.single_instance([], fact, '0')
