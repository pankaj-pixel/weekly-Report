
from common.customers.tefuk.ciq.rssd import RadioDataItemLte
from common.customers.tefuk.constants import (LAYERS_TEF_NR5G, LAYERS_VF_NR5G,
                                              TEFUK, VFUK)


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


def both_operators_with_one_carrier_in_node(databuild_item: RadioDataItemLte):
    site_databuild = databuild_item.site_databuild
    node_id = databuild_item.site_id

    tef_carriers = site_databuild.unique_carriers(node_id, TEFUK)
    vf_carriers = site_databuild.unique_carriers(node_id, VFUK)

    return all([
        len([*tef_carriers]) == 1,
        len([*vf_carriers]) == 1
    ])


def fdd_and_tdd_in_single_logical_node(databuild_item: RadioDataItemLte):
    site_databuild = databuild_item.site_databuild

    all_fdd_cells = site_databuild.fdd_cells()
    all_tdd_cells = site_databuild.tdd_cells()

    unique_fdd_nodes = {cell.site_id for cell in all_fdd_cells}
    unique_tdd_nodes = {cell.site_id for cell in all_tdd_cells}

    return len(unique_fdd_nodes.intersection(unique_tdd_nodes)) == 1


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


def node_has_band(databuild_item: RadioDataItemLte, band: int):
    node_id = databuild_item.site_id
    site_databuild = databuild_item.site_databuild
    bands = site_databuild.bands(node_id=node_id)
    return band & bands > 0


# TODO: need to map this to HW somehow?
def lnbts_actinterenbdlcaggr_enabled(databuild_item: RadioDataItemLte, band: int):
    return all([
        not databuild_item.is_airscale,
        not node_has_band(databuild_item, band),
        any([
            False
        ])
    ])


'''
LNBTS contains L2300 cells

LNBTS does NOT contain L2300  cells
AND All TEF Carriers are located on a single System Module
AND All VF Carriers are located on a single System Module

LNBTS does NOT contain L2300  cells
AND Either TEF or VF have FDD Carriers distributed across multiple System Modules

'''


def either_operator_with_more_than_one_carrier_in_node(databuild_item: RadioDataItemLte):
    site_databuild = databuild_item.site_databuild
    node_id = databuild_item.site_id

    tef_carriers = site_databuild.unique_carriers(node_id, TEFUK)
    vf_carriers = site_databuild.unique_carriers(node_id, VFUK)

    return any([
        len([*tef_carriers]) > 1,
        len([*vf_carriers]) > 1
    ])


def no_more_than_n_fdd_cells_in_node(databuild_item: RadioDataItemLte, operator: int, limit: int):
    site_databuild = databuild_item.site_databuild
    node_id = databuild_item.site_id

    fdd_cells = site_databuild.fdd_cells(node_id=node_id, operator=operator)

    return len([*fdd_cells]) <= limit


def single_earfcn_in_antenna_line(databuild_item: RadioDataItemLte):
    site_databuild = databuild_item.site_databuild

    tef_bands = site_databuild.bands(operator=TEFUK)
    vf_bands = site_databuild.bands(operator=VFUK)

    return tef_bands & vf_bands == 0


def two_earfcn_in_antenna_line(databuild_item: RadioDataItemLte):
    site_databuild = databuild_item.site_databuild

    tef_bands = site_databuild.bands(operator=TEFUK)
    vf_bands = site_databuild.bands(operator=VFUK)

    return tef_bands & vf_bands > 0


def any_tef_cells_in_node(databuild_item: RadioDataItemLte):
    site_databuild = databuild_item.site_databuild
    node_id = databuild_item.site_id

    tef_cells = site_databuild.cells(node_id=node_id, operator=TEFUK)

    return len([*tef_cells]) > 0


def any_vf_cells_in_node(databuild_item: RadioDataItemLte):
    site_databuild = databuild_item.site_databuild
    node_id = databuild_item.site_id

    vf_cells = site_databuild.cells(node_id=node_id, operator=VFUK)

    return len([*vf_cells]) > 0


def all_tef_cells_in_single_node(databuild_item: RadioDataItemLte):
    site_databuild = databuild_item.site_databuild
    node_id = databuild_item.site_id

    this_node = site_databuild.operator_cells(TEFUK, node_id)
    all_nodes = site_databuild.operator_cells(TEFUK)

    return len([*this_node]) == len([*all_nodes])


def all_vf_cells_in_single_node(databuild_item: RadioDataItemLte):
    site_databuild = databuild_item.site_databuild
    node_id = databuild_item.site_id

    this_node = site_databuild.operator_cells(VFUK, node_id)
    all_nodes = site_databuild.operator_cells(VFUK)

    return len([*this_node]) == len([*all_nodes])


def all_tef_fdd_cells_in_single_node(databuild_item: RadioDataItemLte):
    site_databuild = databuild_item.site_databuild

    all_fdd_cells = site_databuild.fdd_cells(operator=TEFUK)
    unique_nodes = {cell.site_id for cell in all_fdd_cells}

    return len(unique_nodes) <= 1


def all_vf_fdd_cells_in_single_node(databuild_item: RadioDataItemLte):
    site_databuild = databuild_item.site_databuild

    all_fdd_cells = site_databuild.fdd_cells(operator=VFUK)
    unique_nodes = {cell.site_id for cell in all_fdd_cells}

    return len(unique_nodes) <= 1


def trs_qosvf(databuild_item: RadioDataItemLte):
    node_id = databuild_item.site_id
    site_databuild = databuild_item.site_databuild
    build_code = _build_code_from_trs_databuild(node_id, site_databuild)
    if '_Q3B_' in build_code:
        return True
    return False


def no_more_than_n_tdd_cells_in_node(databuild_item: RadioDataItemLte, operator: int, limit: int):
    site_databuild = databuild_item.site_databuild
    node_id = databuild_item.site_id

    tdd_cells = site_databuild.tdd_cells(node_id=node_id, operator=operator)

    return len([*tdd_cells]) <= limit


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


def any_cell_has_nr5g_relationship(databuild_item: RadioDataItemLte):
    # TODO:  what does this even mean...??? assume if co-sited nr5g then True...
    # return True
    return any([
        co_sited_nr5g_macro_site(databuild_item),
        co_sited_nr5g_small_cell(databuild_item)
    ])


def co_sited_nr5g_macro_site(databuild_item: RadioDataItemLte):
    nr5g_layers = [*LAYERS_TEF_NR5G, *LAYERS_VF_NR5G]

    for layer in nr5g_layers:
        if databuild_item.has_layer(layer):
            return True

    return False


def co_sited_nr5g_small_cell(databuild_item: RadioDataItemLte):
    # TODO: how do we know what a small cell nr5g is...???  assume False...
    return False


def no_more_than_one_carrier_per_operator(databuild_item: RadioDataItemLte):
    site_databuild = databuild_item.site_databuild
    node_id = databuild_item.site_id

    tef_carriers = site_databuild.unique_carriers(node_id, TEFUK)
    vf_carriers = site_databuild.unique_carriers(node_id, VFUK)

    return all([
        len([*tef_carriers]) <= 1,
        len([*vf_carriers]) <= 1
    ])


def more_than_one_carrier_per_operator(databuild_item: RadioDataItemLte):
    site_databuild = databuild_item.site_databuild
    node_id = databuild_item.site_id

    tef_carriers = site_databuild.unique_carriers(node_id, TEFUK)
    vf_carriers = site_databuild.unique_carriers(node_id, VFUK)

    return all([
        len([*tef_carriers]) > 1,
        len([*vf_carriers]) > 1
    ])


def number_of_sectors(databuild_item: RadioDataItemLte):
    site_databuild = databuild_item.site_databuild
    node_id = databuild_item.site_id

    sectors = site_databuild.sectors(node_id)

    return len([*sectors])


def has_band_with_mimo(databuild_item: RadioDataItemLte, band, mimo):
    site_databuild = databuild_item.site_databuild
    mimo_by_band = site_databuild.band_mimo_types()
    if (band, mimo) in mimo_by_band:
        return True
    return False


def site_has_band(databuild_item: RadioDataItemLte, band: int):
    site_databuild = databuild_item.site_databuild
    bands = site_databuild.bands()
    return band & bands > 0


def no_more_than_n_other_band_in_node(databuild_item: RadioDataItemLte, own_band: int, n: int = 1):
    site_id = databuild_item.site_id
    other_bands = databuild_item.site_databuild.bands(
        node_id=site_id) - own_band
    return bin(other_bands).count('1') <= n


def more_than_n_other_band_in_node(databuild_item: RadioDataItemLte, own_band: int, n: int = 1):
    site_id = databuild_item.site_id
    other_bands = databuild_item.site_databuild.bands(
        node_id=site_id) - own_band


def no_more_than_n_vf_carriers_in_node(databuild_item: RadioDataItemLte, n: int = 1):
    site_id = databuild_item.site_id
    carriers = databuild_item.site_databuild.unique_carriers(
        node_id=site_id, operator=VFUK)
    return len(carriers) <= n


def more_than_n_vf_carriers_in_node(databuild_item: RadioDataItemLte, n: int = 1):
    site_id = databuild_item.site_id
    carriers = databuild_item.site_databuild.unique_carriers(
        node_id=site_id, operator=VFUK)
    return len(carriers) > n


def no_more_than_n_vf_carriers_in_site(databuild_item: RadioDataItemLte, n: int = 1):
    carriers = databuild_item.site_databuild.unique_carriers(
        operator=VFUK)
    return len(carriers) <= n


def more_than_n_vf_carriers_in_site(databuild_item: RadioDataItemLte, n: int = 1):
    carriers = databuild_item.site_databuild.unique_carriers(
        operator=VFUK)
    return len(carriers) > n


def no_more_than_n_vf_fdd_carriers_in_site(databuild_item: RadioDataItemLte, n: int = 1):
    carriers = databuild_item.site_databuild.unique_fdd_carriers(
        operator=VFUK)
    return len(carriers) <= n


def more_than_n_vf_fdd_carriers_in_site(databuild_item: RadioDataItemLte, n: int = 1):
    carriers = databuild_item.site_databuild.unique_fdd_carriers(
        operator=VFUK)
    return len(carriers) > n


def no_more_than_n_vf_tdd_carriers_in_site(databuild_item: RadioDataItemLte, n: int = 1):
    carriers = databuild_item.site_databuild.unique_tdd_carriers(
        operator=VFUK)
    return len(carriers) <= n


def more_than_n_vf_tdd_carriers_in_site(databuild_item: RadioDataItemLte, n: int = 1):
    carriers = databuild_item.site_databuild.unique_tdd_carriers(
        operator=VFUK)
    return len(carriers) > n


def no_more_than_n_tef_tdd_carriers_in_site(databuild_item: RadioDataItemLte, n: int = 1):
    carriers = databuild_item.site_databuild.unique_tdd_carriers(
        operator=TEFUK)
    return len(carriers) <= n


def more_than_n_tef_tdd_carriers_in_site(databuild_item: RadioDataItemLte, n: int = 1):
    carriers = databuild_item.site_databuild.unique_tdd_carriers(
        operator=TEFUK)
    return len(carriers) > n


def no_more_than_n_other_band_in_site(databuild_item: RadioDataItemLte, own_band: int, n: int = 1):
    other_bands = databuild_item.site_databuild.bands() - own_band
    return bin(other_bands).count('1') <= n


def more_than_n_other_band_in_site(databuild_item: RadioDataItemLte, own_band: int, n: int = 1):
    other_bands = databuild_item.site_databuild.bands() - own_band
    return bin(other_bands).count('1') > n


def no_more_than_n_tef_carriers_in_node(databuild_item: RadioDataItemLte, n: int = 1):
    site_id = databuild_item.site_id
    carriers = databuild_item.site_databuild.unique_carriers(
        node_id=site_id, operator=TEFUK)
    return len(carriers) <= n


def more_than_n_tef_carriers_in_node(databuild_item: RadioDataItemLte, n: int = 1):
    site_id = databuild_item.site_id
    carriers = databuild_item.site_databuild.unique_carriers(
        node_id=site_id, operator=TEFUK)
    return len(carriers) > n


def co_sited_vf_nr5g_site(databuild_item: RadioDataItemLte):
    layers = databuild_item.layers
    vf_nr5g_layers = [
        layer for layer in layers if layer in LAYERS_VF_NR5G
    ]
    return len(vf_nr5g_layers) > 0


def any_cell_in_sector_has_nr5g_relationship(databuild_item: RadioDataItemLte):
    # TODO:  what does this even mean...??? assume if co-sited nr5g then True...
    return any([
        co_sited_nr5g_macro_site(databuild_item),
        co_sited_nr5g_small_cell(databuild_item)
    ])


def no_more_than_n_tef_carriers_in_site(databuild_item: RadioDataItemLte, n: int = 1):
    carriers = databuild_item.site_databuild.unique_carriers(
        operator=TEFUK)
    return len(carriers) <= n


def more_than_n_tef_carriers_in_site(databuild_item: RadioDataItemLte, n: int = 1):
    carriers = databuild_item.site_databuild.unique_carriers(
        operator=TEFUK)
    return len(carriers) > n


def single_carrier_in_site(databuild_item: RadioDataItemLte):
    carriers = databuild_item.site_databuild.unique_carriers()
    return len(carriers) == 1


def multiple_carriers_in_site(databuild_item: RadioDataItemLte):
    carriers = databuild_item.site_databuild.unique_carriers()
    return len(carriers) > 1


def has_vf_sectors(databuild_item: RadioDataItemLte, band: int, sectors):
    node_id = databuild_item.site_id
    sector_code = databuild_item.site_databuild.sectors_code(
        node_id=node_id, operator=VFUK, band=band
    )
    return sector_code & sectors > 0


def has_tef_sectors(databuild_item: RadioDataItemLte, band: int, sectors):
    node_id = databuild_item.site_id
    sector_code = databuild_item.site_databuild.sectors_code(
        node_id=node_id, operator=TEFUK, band=band
    )
    return sector_code & sectors > 0


def node_has_band_with_mimo_type(databuild_item: RadioDataItemLte, band: int, mimo):
    node_id = databuild_item.site_id
    site_databuild = databuild_item.site_databuild

    cells = site_databuild.cells(node_id=node_id)
    cells = [cell for cell in cells if cell.mimo == mimo]

    return len(cells) > 0
