import logging

from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import Fact
from common.customers.tefuk.design.rules.engine.conditions import is_dss_cell

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'CRMINFO'


class RuleSetCRMINFO(RuleSet):

    def apply(self):
        fact = Fact(self.data)

        if is_dss_cell.evaluate(fact):
            self.single_instance([], fact, 0)
