import logging
import os
import re

from common.core.basestation import (Component, Node, Site, SiteBuilder,
                                     SiteContainer)
from common.customers.tefuk.builders import (GsmSiteBuilder, LteSiteBuilder,
                                             Nr5gSiteBuilder,
                                             TxMigrationPackBuilder,
                                             WcdmaSiteBuilder)
from common.customers.tefuk.ciq.ciq import CIQTemplate
from common.customers.tefuk.ciq.config import SHEET_CONFIG
from common.customers.tefuk.ciq.rules import DATABUILD_RULES
from common.customers.tefuk.constants import RSSD_SHEET_NAMES, TSSD_SHEET_NAMES
from common.vendors.nokia.raml.document import RAML20Output

logger = logging.getLogger('tefuk')

LWD = '/tmp/nokia_site_pack'

try:
    os.makedirs(LWD)
except FileExistsError:
    pass


BUILDERS = {
    r'.+_2G_.+': GsmSiteBuilder,
    r'.+_3G_.+': WcdmaSiteBuilder,
    r'.+_4G_.+': LteSiteBuilder,
    r'.+_5G_.+': Nr5gSiteBuilder,
}


def builder_selector(file_key, domains):
    if domains & 2 == 0:
        return TxMigrationPackBuilder
    else:
        for regex in BUILDERS:
            if re.search(regex, file_key):
                return BUILDERS.get(regex, SiteBuilder)

    return SiteBuilder


class NokiaSitePack:
    TRS_SHEETS = set(TSSD_SHEET_NAMES)
    RADIO_SHEETS = set(RSSD_SHEET_NAMES)
    ALLOWED_SHEETS = set(SHEET_CONFIG.keys())

    def __init__(self, databuild_file, file_key=None,
                 domains=None, output=None):
        self.databuild_file = databuild_file
        self.file_key = file_key if file_key is not None else ''
        self.domains = domains if domains is not None else 0
        self.output = output() if output is not None else RAML20Output()
        self.sites = SiteContainer()

    def _outfilename(self):
        basename = os.path.basename(self.file_key)
        outfilename = basename.replace('.xlsx', '').replace(' ', '_')
        return f'{outfilename}.xml'

    def create_site_pack(self):
        data = self._data()
        self._process_data(data)

        build_artefacts = []

        for site in self.sites:
            site_mos = site.build()
            build_artefacts.extend(site_mos)

        logger.info(
            f'Building output with {len(build_artefacts)} artefacts...')

        outfiles = []
        outfile = os.path.join(LWD, self._outfilename())
        _outfiles = self.output.write(build_artefacts, outfile)
        outfiles.extend(_outfiles)

        return outfiles

    def _data(self):
        ciq = CIQTemplate(self.databuild_file, 'any', DATABUILD_RULES)
        data = ciq.data
        #logger.debug(f'CIQ DATA: {data}')
        return data

    def _process_data(self, data):
        target_sources = sorted(
            set(data.keys()).intersection(self.ALLOWED_SHEETS))

        logger.info(
            f'Found {len(target_sources)} valid sheets for '
            f'processing: {target_sources}'
        )

        for source in target_sources:
            source_config = SHEET_CONFIG.get(source, {})
            source_domain = source_config.get('domain', '')
            SourceModel = source_config.get('model', None)

            for item in data[source]:
                node_id = self._node_id(source, item)
                databuild = SourceModel(item)

                component_id = self._component_id(source, item)
                component = Component(
                    component_id, databuild=databuild, domain=source_domain)

                site_id = self._site_id(source, item)

                logger.debug(
                    f'Processing site={site_id}, node={node_id}, '
                    f'component={component_id}')

                if site_id in self.sites:
                    site = self.sites.get_site(site_id)
                    if node_id in site:
                        node = site.get_node(node_id)
                        node.add_component(component)
                    else:
                        node = Node(node_id)
                        node.add_component(component)
                        site.add_node(node)
                else:
                    builder = builder_selector(self.file_key, self.domains)
                    logger.debug(f'Building site={site_id} with {builder}')
                    site = Site(id=site_id, builder=builder)
                    node = Node(node_id)
                    node.add_component(component)
                    site.add_node(node)
                    self.sites.append(site)

        return self.sites

    def _site_id(self, source, data):
        # site_id = data.get(SITE_REFERENCE_ATTR, 0)

        site_id = SHEET_CONFIG.get(source, {}).get('site_id_attr', '')
        return self._id_by_attr(data, [site_id])

        return site_id

    def _node_id(self, source, data):
        node_id_attrs = SHEET_CONFIG.get(source, {}).get('node_id_attrs', [])
        return self._id_by_attr(data, node_id_attrs)

    def _component_id(self, source, data):
        component_id_attrs = SHEET_CONFIG.get(
            source, {}).get('component_id_attrs', [])
        return self._id_by_attr(data, component_id_attrs)

    def _id_by_attr(self, data, attrs):
        for attr in attrs:
            _id = data.get(attr, None)
            if _id is not None:
                break
        else:
            _id = 0

        return _id
