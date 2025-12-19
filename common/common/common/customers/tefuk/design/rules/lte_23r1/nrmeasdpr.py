import logging

from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import Fact
from common.customers.tefuk.design.rules.engine.conditions import (
    co_sited_tef_nr5g, tef_cells_in_lnbts)

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'NRMEASDPR'


class RuleSetNRMEASDPR(RuleSet):

    def apply(self):
        fact = Fact(self.data)

        if all([
            tef_cells_in_lnbts.evaluate(fact),
            co_sited_tef_nr5g.evaluate(fact)
        ]):
            self.single_instance([], fact, '0')
