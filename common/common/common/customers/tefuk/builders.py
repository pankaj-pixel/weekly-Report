import copy
import logging
import re

import common.customers.tefuk.design.rules as rules
import common.vendors.nokia.raml.dn as dn
from common.configuration import parameter_value
from common.core.basestation import SiteBuilder
from common.customers.tefuk.ciq.rssd import RadioDataLte
from common.customers.tefuk.design.rules.base import RuleSet
from common.database.models.tefuk import (EquipmentTemplate, RadioTemplate,
                                          equipment_template_schema,
                                          radio_template_schema,
                                          trs_template_set,
                                          trs_templates_set_schema)
from common.vendors.nokia.raml.document import Document
from common.vendors.nokia.raml.mo import ManagedObject

logger = logging.getLogger('tefuk')


def dynamic_import(name):
    components = name.split('.')
    mod = __import__(components[0])
    for comp in components[1:]:
        mod = getattr(mod, comp)
    return mod


def class_abbr_from_module(module):
    return module.split('.')[-1].upper()


def object_class(module):
    class_abbr = module.split(".")[-1].upper()
    if class_abbr in ('BASE', ):
        obj_name = 'RuleSet'
    else:
        obj_name = f'RuleSet{class_abbr}'
    fq_path = '.'.join([module, obj_name])
    obj = dynamic_import(fq_path)
    return obj


BUILD_CODE_TO_TEMPLATE_META_MAP = {
    r'^2\w_.+_ESM\w.+': (4, 'GSM_ESM'),
    r'^2\w_.+_FSM\w.+': (4, 'GSM_FSM'),
    r'^3\w_.+': (2, 'WCDMA'),
    r'^4\w_.+': (1, 'LTE'),
    r'^5\w_.+': (8, '5G'),
    r'^S\w_.+': (1, 'LTE')
}

LTE_RADIO_DESIGN_VERSION = parameter_value('NOKIA_LTE_RADIO_DESIGN_VERSION')
LTE_RADIO_MOC_VERSION_REGEX = parameter_value(
    'NOKIA_LTE_RADIO_RELEASE_VERSION')

GSM_RADIO_DESIGN_VERSION = parameter_value('NOKIA_GSM_FSM_TRS_DESIGN_VERSION')
GSM_RADIO_MOC_VERSION_REGEX = parameter_value(
    'NOKIA_GSM_FSM_TRS_RELEASE_VERSION')

RULES = {
    class_abbr_from_module(key): object_class(key)
    for key in rules.RULES[LTE_RADIO_MOC_VERSION_REGEX].keys()
    if key.split('.')[-1] not in ('engine', 'conditions', 'complex_conditions')
}


def build_transport(site, empty_elements=False):
    output = []
    for node in site.nodes:
        node_id = node.id
        trs_components = [
            component for component in node.components
            if component.databuild.TYPE == 'transport'
        ]
        for component in trs_components:
            logger.info(
                f'Building out {site.id}:{node_id}:{component.id}')

            logger.info(f'Component data: {component.databuild.data}')
            databuild = component.databuild
            data = databuild.data
            build_code = data.get('build_code', '')
            templates = _get_templates(build_code, empty_elements)

            component.databuild.templates = templates
            logger.debug(f'Component: {component.id}')

            logger.info(
                f'Fetched {len(templates)} templates for {build_code}')

            logger.info(f'Applying databuild rules...')

            output_data = _translate_data(
                databuild.output_schemas, data)

            ids = databuild.ids()

            models = _models(templates)
            models = _update_models(models, output_data, ids)
            managed_objects = _create_managed_objects(models, ids)
            output.extend(managed_objects)
    return output


def _template_meta_selector(build_code):
    for regexp, meta in BUILD_CODE_TO_TEMPLATE_META_MAP.items():
        if re.match(regexp, build_code):
            return meta
    return (0, 'UNDEFINED')


def _get_templates(build_code, empty_elements):
    template_meta = _template_meta_selector(build_code)
    technology, label = template_meta
    design = parameter_value(f'NOKIA_{label}_TRS_DESIGN_VERSION')
    release = parameter_value(f'NOKIA_{label}_TRS_RELEASE_VERSION')

    rows = trs_template_set(technology, build_code, release, design)

    # REMOVE MO CLASSES THAT NETACT DOES NOT PROCESS CORRECTLY!
    if not empty_elements:
        exclude = ('TAC', 'TNLSVC', 'IPRTV6', 'FIREWALL', 'PKTFLTR', 'XPAP')
        rows = [row for row in rows if row.class_abbr not in exclude]

    return trs_templates_set_schema.dump(rows)


def _translate_data(schemas, data):
    translated_data = {}
    for schema_class in schemas:
        schema = schema_class()
        translated = schema.dump(data)

        logger.info('translated => {}'.format(translated))

        translated_data.update(translated)
    return translated_data


def _models(templates):
    models = []
    for template in templates:
        data = template['data']
        dn = (template['dn_mask'] if template['dn_mask']
              is not None else template['dn'])
        model = {
            dn: {
                'adaptation': template['adaptation'],
                'version': template['version'],
                'data': {**data}
            }
        }
        models.append(model)
    return models


def _update_models(models, interface_data, ids=None):
    for label, value in interface_data.items():
        for model in models:
            _update_par(label, model, value)
    for model in models:
        _update_ref_dns(model, ids)
    return models


def _update_par(label, model, new_value):
    for key, value in model.items():
        if isinstance(value, dict):
            _update_par(label, value, new_value)
        elif isinstance(value, list):
            if ':' in label:
                inst, abbr_name = label.split(':')
            else:
                abbr_name = label
            if key == abbr_name:
                logger.info('Updating List {}({}) => {}'.format(
                    key, label, new_value
                ))
                model[key].append(new_value)
        elif (isinstance(value, str) or
                isinstance(value, int) or
                isinstance(value, float)):
            if _match_placeholder(label, value):
                logger.info('Updating {}({}) => {}'.format(
                    key, label, new_value
                ))
                model[key] = new_value


def _update_ref_dns(model, ids):
    for key, value in model.items():
        if isinstance(value, dict):
            _update_ref_dns(value, ids)
        elif isinstance(value, list):
            for index, list_item in enumerate(value):
                if re.search(r'\${\w+}', str(list_item)):
                    new_value = dn.replace_ids(list_item, ids)
                    logger.info('Updating {} => {}'.format(
                        key, new_value
                    ))
                    value[index] = new_value
        elif isinstance(value, str):
            if re.search(r'\${\w+}', value):
                new_value = dn.replace_ids(value, ids)
                logger.info('Updating {} => {}'.format(
                    key, new_value
                ))
                model[key] = new_value


def _create_managed_objects(models, ids=None):
    managed_objects = []
    for model in models:
        for dn_mask, model_data in model.items():
            if ids is None:
                ids = {}
            real_dn = dn.replace_ids(dn_mask, ids)
            mo = ManagedObject(
                real_dn,
                version=model_data['version'],
                adaptation=model_data['adaptation']
            )
            logger.debug(f'Created MO {real_dn}')
            parameters = model_data['data']
            mo.add_parameters(parameters)
            # logger.debug(mo.as_dict())
            managed_objects.append(mo)
    return managed_objects


def _match_placeholder(label, value):
    if label == value:
        # logger.info(f'Placeholder matches for "{label}":"{value}"')
        return True

    from thefuzz import fuzz

    preprocessed_label = str(label).replace('_', ' ')
    preprocessed_label = preprocessed_label.lower()

    preprocessed_value = str(value).lower()

    ratio = fuzz.token_sort_ratio(
        str(preprocessed_label), str(preprocessed_value))

    if ratio > 98:
        logger.info(f'Placeholder match with NLP for '
                    f'"{label}":"{value}" ({ratio}%)')
        return True

    return False


def build_site_radio(component):
    component_id = component.id
    site_id = component.databuild.site_id
    component.id = site_id
    logger.info(f'Building site component: {component}')
    logger.debug(F'Site data {component_id}: {component.databuild.data}')

    templates = RadioTemplate.select().where(
        (RadioTemplate.operator.bin_and(3) > 0) &
        (RadioTemplate.design_version == LTE_RADIO_DESIGN_VERSION) &
        (RadioTemplate.version.regexp(LTE_RADIO_MOC_VERSION_REGEX)) &
        (RadioTemplate.domain.bin_and(5) > 0)
    ).order_by(RadioTemplate.dn_mask)
    mos = []

    for template in templates:
        logger.debug(f'Processing {template.class_abbr}...')
        class_abbr = template.class_abbr
        RuleClass = RULES.get(class_abbr, RuleSet)
        instance_rule = RuleClass(
            component.databuild, radio_template_schema.dump(template))
        instance_rule.apply()
        instance_rule.dn_ids = {
            '${mrbtsId}': instance_rule.data.site_id,
            '${lnbtsId}': instance_rule.data.site_id,
            '${lncelId}': instance_rule.data.cell_id
        }
        models = [{item['dn']: item} for item in instance_rule.final()]
        ids = {'mrbtsId': instance_rule.data.site_id}
        for model in models:
            _update_ref_dns(model, ids)
        class_mos = _create_managed_objects(models, None)
        mos.extend(class_mos)

    logger.debug(f'Created {len(mos)} SITE managed objects...')
    return mos


def build_cell_radio(component):
    logger.info(f'Building cell component: {component}')

    operator = component.databuild.operator

    templates = RadioTemplate.select().where(
        (RadioTemplate.operator.bin_and(operator) > 0) &
        (RadioTemplate.design_version == LTE_RADIO_DESIGN_VERSION) &
        (RadioTemplate.version.regexp(LTE_RADIO_MOC_VERSION_REGEX)) &
        (RadioTemplate.domain.bin_and(2) > 0)
    ).order_by(RadioTemplate.dn_mask)
    mos = []

    for template in templates:
        logger.debug(f'Processing {template.class_abbr}...')
        class_abbr = template.class_abbr
        RuleClass = RULES.get(class_abbr, RuleSet)
        instance_rule = RuleClass(
            component.databuild, radio_template_schema.dump(template))
        instance_rule.apply()
        instance_rule.dn_ids = {
            '${mrbtsId}': instance_rule.data.site_id,
            '${lnbtsId}': instance_rule.data.site_id,
            '${lncelId}': instance_rule.data.cell_id
        }
        models = [{item['dn']: item} for item in instance_rule.final()]
        ids = {
            'mrbtsId': instance_rule.data.site_id,
            'lnbtsId': instance_rule.data.site_id,
            'lncelId': instance_rule.data.cell_id
        }
        for model in models:
            _update_ref_dns(model, ids)
        class_mos = _create_managed_objects(models, None)
        mos.extend(class_mos)

    logger.debug(f'Created {len(mos)} CELL managed objects...')
    return mos


def build_raml(mos, raml=21, gsm=False):
    scf = Document(raml, gsm)
    for mo in mos:
        scf.add_managed_object(mo)
    return scf


def _node_data(node):
    data = [
        component for component in copy.deepcopy(node.components)
        if component.databuild.TYPE in ['site', 'site/cell']
        and component.databuild.site_id == node.id
    ]

    return data.pop() if data else None


def _cell_data(node):
    data = [
        component for component in node.components
        if component.databuild.TYPE in ['cell', 'site/cell']
    ]

    return data if data else None


class TxMigrationPackBuilder(SiteBuilder):
    def build(self):
        logger.info(f'Building Tx Migration site pack for {self.site.id}')
        self._content()  # just log the

        trs_output = build_transport(self.site)

        return trs_output


class LteSiteBuilder(SiteBuilder):
    def build(self):
        self._content()

        output = []

        radio_output = self.build_radio(self.site)
        logger.info(f'Created {len(radio_output)} radio MOs...')
        output.extend(radio_output)

        trs_output = build_transport(self.site, empty_elements=True)
        logger.info(f'Created {len(trs_output)} transport MOs...')
        output.extend(trs_output)

        eqm_output = self.build_eqm(self.site)
        logger.info(f'Created {len(eqm_output)} equipment MOs...')
        output.extend(eqm_output)

        return output

    def build_radio(self, site):
        output = []

        site_databuild = RadioDataLte(site)

        for node in site.nodes:
            node_id = node.id
            site_data = [
                component for component in copy.deepcopy(node.components)
                if component.databuild.TYPE in ['site', 'site/cell']
                and component.databuild.site_id == node_id
            ]

            logger.debug(f'Site data: {site_data}')

            if site_data:
                site_data = site_data.pop()
                site_data.databuild.site_databuild = site_databuild
                site_mos = build_site_radio(site_data)
                output.extend(site_mos)

            cell_data = [
                component for component in node.components
                if component.databuild.TYPE in ['cell', 'site/cell']
            ]

            for cell in cell_data:
                cell.databuild.site_databuild = site_databuild
                cell_mos = build_cell_radio(cell)
                output.extend(cell_mos)

        return output

    def build_eqm(self, site):
        output = []

        site_databuild = RadioDataLte(site)

        for node in site.nodes:
            node_id = node.id
            site_data = [
                component for component in copy.deepcopy(node.components)
                if component.databuild.TYPE in ['site', 'site/cell']
                and component.databuild.site_id == node_id
            ]

            logger.info(f'Building SCF equipment: {self.site.id}:{node_id}')

            if len(site_data) > 0:
                site_data = site_data.pop()
            else:
                site_data = None

            if site_data is not None:
                databuild = site_data.databuild
                site_databuild = databuild.site_databuild

                q_code = databuild.quantum_code.qcode
                bands = site_databuild.bands(node_id=node_id)
                operator = databuild.operator

                templates = EquipmentTemplate.select().where(
                    (EquipmentTemplate.q_code == q_code) &
                    (EquipmentTemplate.bands == bands) &
                    (EquipmentTemplate.operator == operator)
                ).order_by(EquipmentTemplate.dn_mask)

                if not templates:
                    logger.warning(
                        f'No equipment templates found for {q_code}')

                for template in templates:
                    class_abbr = template.class_abbr
                    RuleClass = RULES.get(class_abbr, RuleSet)
                    instance_rule = RuleClass(
                        site_data.databuild,
                        equipment_template_schema.dump(template))
                    instance_rule.apply()
                    instance_rule.dn_ids = {
                        '${mrbtsId}': instance_rule.data.site_id,
                        '${lnbtsId}': instance_rule.data.site_id,
                        '${lncelId}': instance_rule.data.cell_id
                    }
                    models = [{item['dn']: item}
                              for item in instance_rule.final()]
                    ids = {'mrbtsId': instance_rule.data.site_id}
                    for model in models:
                        _update_ref_dns(model, ids)
                    class_mos = _create_managed_objects(models, None)
                    output.extend(class_mos)

                logger.debug(f'Created {len(output)} SITE managed objects...')

        return output


class Nr5gSiteBuilder(SiteBuilder):
    def build(self):
        logger.debug(f'Building NR5G for site={self.site.id}')

        trs_output = build_transport(self.site)

        for node in self.site.nodes:
            logger.debug(f'Node: {node.id}')
            node_data = _node_data(node)
            cell_data = _cell_data(node)

            logger.debug(f'Site data={node_data}')
            logger.debug(f'Cell data={cell_data}')

        return [*trs_output]


class WcdmaSiteBuilder(SiteBuilder):
    def build(self):
        logger.debug(f'Building WCDMA for site={self.site.id}')

        trs_output = build_transport(self.site)

        for node in self.site.nodes:
            logger.debug(f'Node: {node.id}')
            node_data = _node_data(node)
            cell_data = _cell_data(node)

            logger.debug(f'Site data={node_data}')
            logger.debug(f'Cell data={cell_data}')

        return [*trs_output]


class GsmSiteBuilder(SiteBuilder):
    def build(self):
        logger.debug(f'Building GSM for site={self.site.id}')

        trs_output = build_transport(self.site)

        for node in self.site.nodes:
            logger.debug(f'Node: {node.id}')
            node_data = _node_data(node)
            cell_data = _cell_data(node)

            logger.debug(f'Site data={node_data}')
            logger.debug(f'Cell data={cell_data}')

        return [*trs_output]
