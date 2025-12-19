
import logging

import common.customers.tefuk.builders as builders
import common.customers.tefuk.design.rules as rules
from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import Fact
from common.customers.tefuk.design.rules.engine.conditions import is_l800

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'EDRX'


class RuleSetEDRX(RuleSet):

    def apply(self):
        fact = Fact(self.data)

        logger.error(f'###{builders.RULES}')
        if is_l800.evaluate(fact):
            self.single_instance([], fact, 0)
