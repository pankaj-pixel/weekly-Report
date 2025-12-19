import logging

import common.core.metadata as core_constants
import common.customers.tefuk.constants as constants
import common.utils.convert as convert
from common.customers.tefuk.ciq.rssd import RadioDataItemLte
from common.customers.tefuk.design.rules.base import RuleSet

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)


class RuleSetMRBTS(RuleSet):

    def apply(self):

        site_name = self.data.parameter_value('site_name').replace(' ', '_')
        if 'ERROR' in site_name:
            site_name = self.data.parameter_value('sit_name').replace(' ', '_')

        bts_name = '_'.join([f'L{self.data.csr}', 'XXXX', site_name])

        specific_pars = {
            'name': bts_name,
            'btsName': bts_name,
        }

        self.update_result(specific_pars, self.data.site_id)
