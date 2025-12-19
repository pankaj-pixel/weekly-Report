import logging

from common.customers.tefuk.design.rules.base import RuleSet

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'LNADJGNB'


# TODO: this rule may require some additional logic...?
class RuleSetLNADJGNB(RuleSet):

    def apply(self):
        instance_pars = {}

        transport = tuple(
            databuild for item in self.data.site_databuild.transport()
            for databuild in item[1]
            if item[0] == self.data.site_id
        )

        if transport:
            transport = transport[0]

            cPlaneIpAddr = transport.data.get(
                'nr5g_tef_inner_cuplane_ip_address', None)

            if cPlaneIpAddr is not None:
                instance_pars = {'cPlaneIpAddr': cPlaneIpAddr}

                self.update_result(instance_pars, 0)
            else:
                logger.warning(
                    f'{CLASS_ABBR} cannot be created - '
                    f'NR5G IP cannot be found...')
