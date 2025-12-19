import copy
import json
import logging

import common.customers.tefuk.constants as constants
import pandas as pd
from common.customers.tefuk.ciq.rssd import RadioDataItemLte
from common.customers.tefuk.design.rules.engine import Action, Fact, Rule
from numpy import nan

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

'''
context
1 = MACRO_FDD
2 = MACRO_TDD
4 = SC_FDD
8 = SC_TDD
16 = MACRO_NR
32 = SC_NR
64 = NBIOT
'''


def fdd_and_tdd_in_single_logical_node(databuild_item: RadioDataItemLte):
    site_databuild = databuild_item.site_databuild

    all_fdd_cells = site_databuild.fdd_cells()
    all_tdd_cells = site_databuild.tdd_cells()

    unique_fdd_nodes = {cell.site_id for cell in all_fdd_cells}
    unique_tdd_nodes = {cell.site_id for cell in all_tdd_cells}

    return len(unique_fdd_nodes.intersection(unique_tdd_nodes)) == 1


def both_operators_with_one_carrier_in_node(databuild_item: RadioDataItemLte):
    site_databuild = databuild_item.site_databuild
    node_id = databuild_item.site_id

    tef_carriers = site_databuild.unique_carriers(node_id, constants.TEFUK)
    vf_carriers = site_databuild.unique_carriers(node_id, constants.VFUK)

    return all([
        len([*tef_carriers]) == 1,
        len([*vf_carriers]) == 1
    ])


def either_operator_with_more_than_one_carrier_in_node(databuild_item: RadioDataItemLte):
    site_databuild = databuild_item.site_databuild
    node_id = databuild_item.site_id

    tef_carriers = site_databuild.unique_carriers(node_id, constants.TEFUK)
    vf_carriers = site_databuild.unique_carriers(node_id, constants.VFUK)

    return any([
        len([*tef_carriers]) > 1,
        len([*vf_carriers]) > 1
    ])


def no_more_than_one_carrier_for_operator_xdd(databuild_item: RadioDataItemLte):
    site_databuild = databuild_item.site_databuild
    node_id = databuild_item.site_id

    tef_fdd_carriers = site_databuild.unique_fdd_carriers(
        node_id, constants.TEFUK)
    tef_tdd_carriers = site_databuild.unique_tdd_carriers(
        node_id, constants.TEFUK)
    vf_fdd_carriers = site_databuild.unique_fdd_carriers(
        node_id, constants.VFUK)

    return all([
        len([*tef_fdd_carriers]) <= 1,
        len([*tef_tdd_carriers]) <= 1,
        len([*vf_fdd_carriers]) <= 1
    ])


def no_more_than_one_carrier_per_operator(databuild_item: RadioDataItemLte):
    site_databuild = databuild_item.site_databuild
    node_id = databuild_item.site_id

    tef_carriers = site_databuild.unique_carriers(node_id, constants.TEFUK)
    vf_carriers = site_databuild.unique_carriers(node_id, constants.VFUK)

    return all([
        len([*tef_carriers]) <= 1,
        len([*vf_carriers]) <= 1
    ])


def single_operator_per_band(databuild_item: RadioDataItemLte):
    band_summary = databuild_item.band_summary

    return band_summary[constants.TEFUK] & band_summary[constants.VFUK] == 0


def any_tef_cells_in_node(databuild_item: RadioDataItemLte):
    site_databuild = databuild_item.site_databuild
    node_id = databuild_item.site_id

    tef_cells = site_databuild.cells(node_id=node_id, operator=constants.TEFUK)

    return len([*tef_cells]) > 0


def any_vf_cells_in_node(databuild_item: RadioDataItemLte):
    site_databuild = databuild_item.site_databuild
    node_id = databuild_item.site_id

    vf_cells = site_databuild.cells(node_id=node_id, operator=constants.VFUK)

    return len([*vf_cells]) > 0


def all_tef_cells_in_single_node(databuild_item: RadioDataItemLte):
    site_databuild = databuild_item.site_databuild
    node_id = databuild_item.site_id

    this_node = site_databuild.operator_cells(constants.TEFUK, node_id)
    all_nodes = site_databuild.operator_cells(constants.TEFUK)

    return len([*this_node]) == len([*all_nodes])


def all_vf_cells_in_single_node(databuild_item: RadioDataItemLte):
    site_databuild = databuild_item.site_databuild
    node_id = databuild_item.site_id

    this_node = site_databuild.operator_cells(constants.VFUK, node_id)
    all_nodes = site_databuild.operator_cells(constants.VFUK)

    return len([*this_node]) == len([*all_nodes])


def all_tef_fdd_cells_in_single_node(databuild_item: RadioDataItemLte):
    site_databuild = databuild_item.site_databuild

    all_fdd_cells = site_databuild.fdd_cells(operator=constants.TEFUK)
    unique_nodes = {cell.site_id for cell in all_fdd_cells}

    return len(unique_nodes) <= 1


def all_vf_fdd_cells_in_single_node(databuild_item: RadioDataItemLte):
    site_databuild = databuild_item.site_databuild

    all_fdd_cells = site_databuild.fdd_cells(operator=constants.VFUK)
    unique_nodes = {cell.site_id for cell in all_fdd_cells}

    return len(unique_nodes) <= 1


def any_cell_has_nr5g_relationship(databuild_item: RadioDataItemLte):
    # TODO:  what does this even mean...??? assume if co-sited nr5g then True...
    return True
    return any([
        co_sited_nr5g_macro_site(databuild_item),
        co_sited_nr5g_small_cell(databuild_item)
    ])


def co_sited_nr5g_macro_site(databuild_item: RadioDataItemLte):
    nr5g_layers = [
        *constants.LAYERS_TEF_NR5G, *constants.LAYERS_VF_NR5G
    ]

    for layer in nr5g_layers:
        if databuild_item.has_layer(layer):
            return True

    return True


def co_sited_nr5g_small_cell(databuild_item: RadioDataItemLte):
    # TODO: how do we know what a small cell nr5g is...???  assume False...
    return False


def number_of_sectors(databuild_item: RadioDataItemLte):
    site_databuild = databuild_item.site_databuild
    node_id = databuild_item.site_id

    sectors = site_databuild.sectors(node_id)

    return len([*sectors])


def any_fdd_cells(databuild_item: RadioDataItemLte):
    site_databuild = databuild_item.site_databuild

    fdd_cells = site_databuild.fdd_cells()

    return len([*fdd_cells]) > 0


def any_tdd_cells(databuild_item: RadioDataItemLte):
    site_databuild = databuild_item.site_databuild

    tdd_cells = site_databuild.tdd_cells()

    return len([*tdd_cells]) > 0


def any_fdd_cells_in_node(databuild_item: RadioDataItemLte):
    site_databuild = databuild_item.site_databuild
    node_id = databuild_item.site_id

    fdd_cells = site_databuild.fdd_cells(node_id)

    return len([*fdd_cells]) > 0


def any_tdd_cells_in_node(databuild_item: RadioDataItemLte):
    site_databuild = databuild_item.site_databuild
    node_id = databuild_item.site_id

    tdd_cells = site_databuild.tdd_cells(node_id)

    return len([*tdd_cells]) > 0


def no_more_than_one_other_band_in_node(databuild_item: RadioDataItemLte, own_band: int):
    site_id = databuild_item.site_id
    other_bands = databuild_item.site_databuild.bands(
        node_id=site_id) - own_band
    return bin(other_bands).count('1') <= 1


def more_than_one_other_band_in_node(databuild_item: RadioDataItemLte, own_band: int):
    site_id = databuild_item.site_id
    other_bands = databuild_item.site_databuild.bands(
        node_id=site_id) - own_band
    return bin(other_bands).count('1') > 1


def no_more_than_n_other_band_in_node(databuild_item: RadioDataItemLte, own_band: int, n: int = 1):
    site_id = databuild_item.site_id
    other_bands = databuild_item.site_databuild.bands(
        node_id=site_id) - own_band
    return bin(other_bands).count('1') <= n


def more_than_n_other_band_in_node(databuild_item: RadioDataItemLte, own_band: int, n: int = 1):
    site_id = databuild_item.site_id
    other_bands = databuild_item.site_databuild.bands(
        node_id=site_id) - own_band
    return bin(other_bands).count('1') > n


def no_more_than_n_other_band_in_site(databuild_item: RadioDataItemLte, own_band: int, n: int = 1):
    other_bands = databuild_item.site_databuild.bands() - own_band
    return bin(other_bands).count('1') <= n


def more_than_n_other_band_in_site(databuild_item: RadioDataItemLte, own_band: int, n: int = 1):
    other_bands = databuild_item.site_databuild.bands() - own_band
    return bin(other_bands).count('1') > n


def no_more_than_n_vf_carriers_in_node(databuild_item: RadioDataItemLte, n: int = 1):
    site_id = databuild_item.site_id
    carriers = databuild_item.site_databuild.unique_carriers(
        node_id=site_id, operator=constants.VFUK)
    return len(carriers) <= n


def more_than_n_vf_carriers_in_node(databuild_item: RadioDataItemLte, n: int = 1):
    site_id = databuild_item.site_id
    carriers = databuild_item.site_databuild.unique_carriers(
        node_id=site_id, operator=constants.VFUK)
    return len(carriers) > n


def no_more_than_n_vf_carriers_in_site(databuild_item: RadioDataItemLte, n: int = 1):
    carriers = databuild_item.site_databuild.unique_carriers(
        operator=constants.VFUK)
    return len(carriers) <= n


def more_than_n_vf_carriers_in_site(databuild_item: RadioDataItemLte, n: int = 1):
    carriers = databuild_item.site_databuild.unique_carriers(
        operator=constants.VFUK)
    return len(carriers) > n


def more_than_one_tef_carrier_in_node(databuild_item: RadioDataItemLte):
    carriers = databuild_item.site_databuild.unique_carriers(
        operator=constants.TEFUK)
    return len(carriers) > 1


def number_of_tdd_carriers(databuild_item: RadioDataItemLte):
    site_id = databuild_item.site_id
    carriers = databuild_item.site_databuild.unique_tdd_carriers(
        node_id=site_id)
    return len(carriers)


def any_cell_in_sector_has_nr5g_relationship(databuild_item: RadioDataItemLte):
    # TODO:  what does this even mean...??? assume if co-sited nr5g then True...
    return any([
        co_sited_nr5g_macro_site(databuild_item),
        co_sited_nr5g_small_cell(databuild_item)
    ])


def node_id_by_cell_id(databuild_item: RadioDataItemLte, cell_id: int):
    site_databuild = databuild_item.site_databuild
    for node_id in site_databuild.node_ids():
        node_cells = site_databuild.cell_ids(node_id=node_id)
        if cell_id in node_cells:
            return node_id
    return -1


def no_more_than_n_tef_carriers_in_site(databuild_item: RadioDataItemLte, n: int = 1):
    carriers = databuild_item.site_databuild.unique_carriers(
        operator=constants.TEFUK)
    return len(carriers) <= n


def more_than_n_tef_carriers_in_site(databuild_item: RadioDataItemLte, n: int = 1):
    carriers = databuild_item.site_databuild.unique_carriers(
        operator=constants.TEFUK)
    return len(carriers) > n


def no_more_than_n_tef_carriers_in_node(databuild_item: RadioDataItemLte, n: int = 1):
    site_id = databuild_item.site_id
    carriers = databuild_item.site_databuild.unique_carriers(
        node_id=site_id, operator=constants.TEFUK)
    return len(carriers) <= n


def more_than_n_tef_carriers_in_node(databuild_item: RadioDataItemLte, n: int = 1):
    site_id = databuild_item.site_id
    carriers = databuild_item.site_databuild.unique_carriers(
        node_id=site_id, operator=constants.TEFUK)
    return len(carriers) > n


def node_has_band(databuild_item: RadioDataItemLte, band: int):
    node_id = databuild_item.site_id
    site_databuild = databuild_item.site_databuild
    bands = site_databuild.bands(node_id=node_id)
    return band & bands > 0


def site_has_band(databuild_item: RadioDataItemLte, band: int):
    site_databuild = databuild_item.site_databuild
    bands = site_databuild.bands()
    return band & bands > 0


def trs_qosvf(databuild_item: RadioDataItemLte):
    node_id = databuild_item.site_id
    site_databuild = databuild_item.site_databuild
    build_code = _build_code_from_trs_databuild(node_id, site_databuild)
    if '_Q3B_' in build_code:
        return True
    return False


def trs_qostv(databuild_item: RadioDataItemLte):
    node_id = databuild_item.site_id
    site_databuild = databuild_item.site_databuild
    build_code = _build_code_from_trs_databuild(node_id, site_databuild)
    if '_Q3A_' in build_code:
        return True
    return False


def trs_qostf(databuild_item: RadioDataItemLte):
    node_id = databuild_item.site_id
    site_databuild = databuild_item.site_databuild
    build_code = _build_code_from_trs_databuild(node_id, site_databuild)
    if '_Q2A_' in build_code:
        return True
    return False


def _build_code_from_trs_databuild(node_id, site_databuild):
    transport = tuple(
        databuild for item in site_databuild.transport()
        for databuild in item[1]
        if item[0] == node_id
    )
    if len(transport) > 0:
        trs_databuild = transport[0]
        build_code = trs_databuild.data.get('build_code', '')
        return build_code
    return ''


def no_more_than_n_vf_carriers_in_site(databuild_item: RadioDataItemLte, n: int = 1):
    carriers = databuild_item.site_databuild.unique_carriers(
        operator=constants.VFUK)
    return len(carriers) <= n


def more_than_n_vf_carriers_in_site(databuild_item: RadioDataItemLte, n: int = 1):
    carriers = databuild_item.site_databuild.unique_carriers(
        operator=constants.VFUK)
    return len(carriers) > n


def co_sited_vf_nr5g_site(databuild_item: RadioDataItemLte):
    layers = databuild_item.layers
    vf_nr5g_layers = [
        layer for layer in layers if layer in constants.LAYERS_VF_NR5G
    ]
    return len(vf_nr5g_layers) > 0


def has_tefuk(databuild_item: RadioDataItemLte):
    site_id = databuild_item.site_id
    operators = databuild_item.site_databuild.operators(node_id=site_id)
    return constants.TEFUK & operators > 0


def has_vfuk(databuild_item: RadioDataItemLte):
    site_id = databuild_item.site_id
    operators = databuild_item.site_databuild.operators(node_id=site_id)
    return constants.VFUK & operators > 0


def has_band_with_mimo(databuild_item: RadioDataItemLte, band, mimo):
    site_databuild = databuild_item.site_databuild
    mimo_by_band = site_databuild.band_mimo_types()
    if (band, mimo) in mimo_by_band:
        return True
    return False


class RuleSet(object):
    @ property
    def dn_ids(self):
        return self._dn_ids

    @ dn_ids.setter
    def dn_ids(self, value):
        self._dn_ids = value

    def __init__(self, databuild_item, template: dict):
        self.data = databuild_item
        self.template = template
        self.parameters = self.template.get('data', {})
        self.dn_ids = {}
        self.result = []

    def apply(self):
        self.result.append({
            'dn': self.template['dn_mask'],
            'data': self.parameters
        })

    def copy_parameters(self):
        return copy.deepcopy(self.parameters)

    def copy_dn_mask(self):
        return copy.deepcopy(self.template.get('dn_mask', '${instance}'))

    def dn(self, dn):
        for var, id in self.dn_ids.items():
            dn = dn.replace(var, str(id))
        return dn

    def final(self):
        for mo in self.result:
            mo['dn'] = self.dn(mo['dn'])
            mo['dn_mask'] = None
            mo['adaptation'] = self.template['adaptation']
            mo['version'] = self.template['version']
            mo['data'] = mo['data']
        return self.result

    def run_rules(self, rules, fact, instance_pars=None):
        instance_pars = self.copy_parameters() if instance_pars is None else instance_pars
        for rulegroup in rules:
            running = {**instance_pars}
            for rule in rulegroup.rules:
                instance_pars = rule.evaluate(fact, instance_pars)
                if instance_pars != running:
                    break
            else:
                logger.warning(f'No match for {rulegroup.title}')

        return instance_pars

    def single_instance(self, rules, fact, instance_id):
        instance_pars = self.run_rules(rules, fact)
        self.update_result(instance_pars, instance_id)

    def update_result(self, instance_pars, instance_id):
        self.parameters.update(instance_pars)

        dn = self.copy_dn_mask()
        dn = dn.replace('${instance}', str(instance_id))

        self.result.append({
            'dn': dn,
            'data': self.parameters
        })

    def multiple_instances(self, class_abbr, instance_data, fact, rules=None, global_rules=None):
        for instance in instance_data:
            conditions, instance_pars, args = instance
            instance_id = instance_pars.get('${instance}', None)

            dn_mask = self.copy_dn_mask()
            static_parameters = self.copy_parameters()

            create_action = Action(static_parameters, create_instance)
            rule = Rule(
                f'Create {class_abbr} instance {instance_id}',
                conditions,
                [create_action]
            )

            mo = rule.evaluate(fact, instance_pars, dn_mask, *args)
            if mo != instance_pars:
                if rules is not None:
                    instance_fact = Fact(instance_id)
                    pars = self.run_rules(rules, instance_fact, mo['data'])
                    mo['data'].update(pars)

                if global_rules is not None:
                    pars = self.run_rules(global_rules, fact, mo['data'])
                    mo['data'].update(pars)

                self.result.append(mo)


def create_instance(fact, *args):
    args = [*args]
    instance_data = args[0]
    parameters = args[1]
    dn_mask = args[2]
    instance = instance_data.get('${instance}', None)

    if instance is not None:
        dn_mask = dn_mask.replace('${instance}', str(instance))

    if '${instance}' in instance_data:
        # logger.debug(f'remove instance: {instance_data}')
        del instance_data['${instance}']

    logger.debug(
        f'Creating instance with: instance={instance} dn={dn_mask} '
        f'parameters={parameters} data={instance_data}'
    )

    parameters.update(instance_data)

    mo = {
        'dn': dn_mask,
        'data': parameters
    }

    return mo
