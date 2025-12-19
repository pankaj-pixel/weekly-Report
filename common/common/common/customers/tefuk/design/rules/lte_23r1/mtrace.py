import logging

from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import Fact
from common.customers.tefuk.design.rules.engine.conditions import (is_rc3,
                                                                   is_tefuk)

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'MTRACE'


def create_instance_rule(fact, *args):
    condition = all([
        fact.is_tefuk,
        fact.is_rc3
    ])
    return condition


class RuleSetMTRACE(RuleSet):

    TCEIPADDRESS = [
        '10.31.43.156',
        '10.31.43.159',
        '10.31.43.162',
        '10.31.43.165',
        '10.31.43.168',
        '10.31.43.171',
        '10.31.43.174',
        '10.31.43.177',
        '10.31.43.180',
        '10.31.43.183'
    ]

    @property
    def instance_data(self):
        ########################################################################
        # INSTANCE RULES
        ########################################################################
        RULE_1 = {
            '${instance}': self.mtrace_id(),
            'lcrId': self.data.cell_id,
            'tceIpAddress': self.rule_3(),
            'traceId': self.rule_2()
        }

        ########################################################################
        # INSTANCE CREATION LOGIC/DATA
        ########################################################################
        INSTANCE_DATA = [
            (
                [is_tefuk, is_rc3],
                RULE_1,
                []
            )
        ]

        return INSTANCE_DATA

    def mtrace_id(self):
        return int(str(self.data.cell_id)[1:])

    def rule_2(self):
        site_id = int(str(self.data.site_id)[1:]) if str(
            self.data.site_id)[0] == '5' else self.data.site_id
        mtrace_id = self.mtrace_id()
        return f'{mtrace_id}{site_id}'

    def rule_3(self):
        csr_last_digit = int(str(self.data.csr)[-1])
        return self.TCEIPADDRESS[csr_last_digit]

    def apply(self):

        fact = Fact(self.data)
        self.multiple_instances(CLASS_ABBR, self.instance_data, fact)
