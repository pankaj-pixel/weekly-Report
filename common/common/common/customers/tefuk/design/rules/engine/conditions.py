import common.customers.tefuk.design.rules.engine.complex_conditions as cmplx
from common.core.metadata import L800, L1800, L2100, L2300
from common.customers.tefuk.constants import (EMS_NOK1, EMS_NOK2, EMS_NOK3,
                                              EMS_NOK4, LAYER_TEF_L7,
                                              LAYER_TEF_L8, LAYER_TEF_L9,
                                              LAYER_TEF_L18, LAYER_TEF_L21,
                                              LAYER_TEF_N7, LAYER_TEF_N34,
                                              LAYER_TEF_N37, LAYER_TEF_U9_F3,
                                              LAYER_TEF_U9_F4, LAYER_VF_IOT,
                                              LAYER_VF_L26, LAYER_VF_N34,
                                              LAYER_VF_U9_F8, LAYER_VF_U9_F9,
                                              LAYER_VF_U21_F5, LAYER_VF_U21_F6,
                                              LAYERS_VF, MIMO2X2, MIMO4X2,
                                              MIMO4X4, MIMO_DISABLED,
                                              MIMO_TYPES, TEFUK, VFUK)
from common.customers.tefuk.design.rules.engine import Condition

is_true = Condition(title='Is True')
is_false = Condition(title='Is False', fn=lambda item, *args: False)


def instance_condition(instance):
    return Condition(
        f'Instance {instance}',
        fn=lambda item, *args: item == instance
    )


################################################################################
# vendor
################################################################################
is_tefuk = Condition(title='Is VMO2 UK', fn=lambda item, *args: item.is_tefuk)
is_not_tefuk = Condition(
    title='Is not VMO2 UK', fn=lambda item, *args: not item.is_tefuk)

tef_cells_in_lnbts = Condition(
    title='TEF cells in LNBTS',
    fn=lambda item,
    *args: cmplx.any_tef_cells_in_node(item)
)

no_tef_cells_in_lnbts = Condition(
    title='No TEF cells in LNBTS',
    fn=lambda item,
    *args: not cmplx.any_tef_cells_in_node(item)
)

only_tef_cells_in_lnbts = Condition(
    title='Only TEF cells in LNBTS',
    fn=lambda item,
    *args: all([
        cmplx.any_tef_cells_in_node(item),
        not cmplx.any_vf_cells_in_node(item)
    ])
)

is_vfuk = Condition(title='Is VF UK', fn=lambda item, *args: item.is_vfuk)
is_not_vfuk = Condition(
    title='Is not VF UK', fn=lambda item, *args: not item.is_vfuk)

vf_cells_in_lnbts = Condition(
    title='VF cells in LNBTS',
    fn=lambda item,
    *args: cmplx.any_vf_cells_in_node(item)
)

only_vf_cells_in_lnbts = Condition(
    title='Only VF cells in LNBTS',
    fn=lambda item,
    *args: all([
        not cmplx.any_tef_cells_in_node(item),
        cmplx.any_vf_cells_in_node(item)
    ])
)


co_sited_tef_nr5g = Condition(
    title='Co-sited NR5G',
    fn=lambda item, *args: cmplx.any_cell_has_nr5g_relationship(item)
)

no_co_sited_tef_nr5g = Condition(
    title='No co-sited NR5G',
    fn=lambda item, *args: not cmplx.any_cell_has_nr5g_relationship(item)
)

co_sited_vf_nr5g = Condition(
    title='Co-sited NR5G site contains VF cells',
    fn=lambda item, *args: cmplx.co_sited_vf_nr5g_site(item)
)

no_co_sited_vf_nr5g = Condition(
    title='Co-sited NR5G site does not contain VF cells',
    fn=lambda item, *args: not cmplx.co_sited_vf_nr5g_site(item)
)


################################################################################
# layer band
################################################################################

is_l700 = Condition(title='Is L700', fn=lambda item, *args: item.is_l700)
is_not_l700 = Condition(title='Is not L700', fn=lambda item,
                        *args: not item.is_l700)

is_l800 = Condition(title='Is L800', fn=lambda item, *args: item.is_l800)
is_not_l800 = Condition(title='Is not L800', fn=lambda item,
                        *args: not item.is_l800)

l800_in_lnbts = Condition(
    title='L800 in LNBTS',
    fn=lambda item,
    *args: cmplx.node_has_band(item, L800)
)

tef_l800_in_lnbts = Condition(
    title='TEF L800 in LNBTS',
    fn=lambda item, *args: all([
        item.has_layer(LAYER_TEF_L8),
        cmplx.node_has_band(item, L800)
    ])
)

l800_not_in_lnbts = Condition(
    title='L800 not in LNBTS',
    fn=lambda item,
    *args: not cmplx.node_has_band(item, L800)
)

is_l900 = Condition(title='Is L900', fn=lambda item, *args: item.is_l900)
is_not_l900 = Condition(title='Is not L900', fn=lambda item,
                        *args: not item.is_l900)

is_l1800 = Condition(title='Is L1800', fn=lambda item, *args: item.is_l1800)
is_not_l1800 = Condition(title='Is not L1800', fn=lambda item,
                         *args: not item.is_l1800)


l1800_in_lnbts = Condition(
    title='L1800 in LNBTS',
    fn=lambda item,
    *args: cmplx.node_has_band(item, L1800)
)
l1800_not_in_lnbts = Condition(
    title='L1800 not in LNBTS',
    fn=lambda item,
    *args: not cmplx.node_has_band(item, L1800)
)

is_l2100 = Condition(title='Is L2100', fn=lambda item, *args: item.is_l2100)
is_not_l2100 = Condition(title='Is not L2100', fn=lambda item,
                         *args: not item.is_l2100)
is_l2100_10mhz = Condition(
    title='Is L2100 10MHz', fn=lambda item, *args: item.is_l2100_10mhz
)
is_not_l2100_10mhz = Condition(
    title='Is not L2100 10MHz', fn=lambda item, *args: not item.is_l2100_10mhz
)

is_l2100_15mhz = Condition(
    title='Is L2100 15MHz', fn=lambda item, *args: item.is_l2100_15mhz
)
is_not_l2100_15mhz = Condition(
    title='Is not L2100 15MHz',
    fn=lambda item, *args: not item.is_l2100_15mhz
)

is_l2300 = Condition(
    title='Is L2300', fn=lambda item, *args: item.is_l2300
)
is_not_l2300 = Condition(
    title='Is not L2300', fn=lambda item, *args: not item.is_l2300
)

is_l2300_c1 = Condition(
    title='Is first L2300 carrier', fn=lambda item, *args: item.is_l2300_c1
)
is_not_l2300_c1 = Condition(
    title='Is not first L2300 carrier',
    fn=lambda item, *args: not item.is_l2300_c1
)

is_l2300_c2 = Condition(
    title='Is second L2300 carrier', fn=lambda item, *args: item.is_l2300_c2
)
is_not_l2300_c2 = Condition(
    title='Is not second L2300 carrier',
    fn=lambda item, *args: not item.is_l2300_c2
)

l2300_in_lnbts = Condition(
    title='L2300 in LNBTS',
    fn=lambda item,
    *args: cmplx.node_has_band(item, L2300)
)
l2300_not_in_lnbts = Condition(
    title='L2300 not in LNBTS',
    fn=lambda item,
    *args: not cmplx.node_has_band(item, L2300)
)

non_l2300_in_lnbts = Condition(
    title='Non-L2300 in LNBTS',
    fn=lambda item,
    *args: item.site_databuild.bands(node_id=item.site_id) - L2300 != 0
)

is_l2600 = Condition(title='Is L2600', fn=lambda item, *args: item.is_l2600)
is_not_l2600 = Condition(title='Is not L2600', fn=lambda item,
                         *args: not item.is_l2600)

is_l800_or_l900 = Condition(
    title='Is L800 or L900', fn=lambda item,
    *args: any([
        item.is_l800,
        item.is_l900
    ])
)

is_l700_or_l900_or_l2100 = Condition(
    title='Is L700, L900 or L2100', fn=lambda item,
    *args: any([
        item.is_l700,
        item.is_l900,
        item.is_l2100
    ])
)

is_not_l800_or_l2300 = Condition(
    title='Is not L800 or L2300', fn=lambda item,
    *args: not any([
        item.is_l800,
        item.is_l2300
    ])
)

co_sited_tef_l900 = Condition(
    title='Co-sited L900',
    fn=lambda item, *args: item.has_layer(LAYER_TEF_L9)
)
no_co_sited_tef_l900 = Condition(
    title='No co-sited L900',
    fn=lambda item, *args: not item.has_layer(LAYER_TEF_L9)
)

co_sited_nr700 = Condition(
    title='Co-sited NR700',
    fn=lambda item, *args: item.has_layer(LAYER_TEF_N7)
)
no_co_sited_nr700 = Condition(
    title='No co-sited NR700',
    fn=lambda item, *args: not item.has_layer(LAYER_TEF_N7)
)

co_sited_nr3400 = Condition(
    title='Co-sited NR3400',
    fn=lambda item, *args: item.has_layer(LAYER_TEF_N34)
)
no_co_sited_nr3400 = Condition(
    title='No co-sited NR3400',
    fn=lambda item, *args: not item.has_layer(LAYER_TEF_N34)
)

co_sited_nr3700 = Condition(
    title='Co-sited NR3700',
    fn=lambda item, *args: item.has_layer(LAYER_TEF_N37)
)
no_co_sited_nr3700 = Condition(
    title='No co-sited NR3700',
    fn=lambda item, *args: not item.has_layer(LAYER_TEF_N37)
)

co_sited_nr3700_40mhz = Condition(
    title='Co-sited NR3700 40MHz',
    fn=lambda item, *args: all([
        item.has_layer(LAYER_TEF_N37),
        item.data.get(LAYER_TEF_N37, 0) == 40
    ])
)

co_sited_nr3700_80mhz = Condition(
    title='Co-sited NR3700 80MHz',
    fn=lambda item, *args: all([
        item.has_layer(LAYER_TEF_N37),
        item.data.get(LAYER_TEF_N37, 0) == 80
    ])
)


co_sited_nr3400_40mhz = Condition(
    title='Co-sited NR3400 40MHz',
    fn=lambda item, *args: all([
        any([
            item.has_layer(LAYER_TEF_N34),
            item.has_layer(LAYER_VF_N34)
        ]),
        any([
            item.data.get(LAYER_TEF_N34, 0) == 40,
            item.data.get(LAYER_VF_N34,  0) == 40
        ])
    ])
)

co_sited_nr3400_50mhz = Condition(
    title='Co-sited NR3400 50MHz',
    fn=lambda item, *args: all([
        any([
            item.has_layer(LAYER_TEF_N34),
            item.has_layer(LAYER_VF_N34)
        ]),
        any([
            item.data.get(LAYER_TEF_N34, 0) == 50,
            item.data.get(LAYER_VF_N34,  0) == 50
        ])
    ])
)


co_sited_vf_u900 = Condition(
    title='Co-sited VF U900',
    fn=lambda item, *args: any([
        item.has_layer(LAYER_VF_U9_F8),
        item.has_layer(LAYER_VF_U9_F9)
    ])
)
co_sited_vf_u2100 = Condition(
    title='Co-sited VF U2100',
    fn=lambda item, *args: any([
        item.has_layer(LAYER_VF_U21_F5),
        item.has_layer(LAYER_VF_U21_F6)
    ])
)
no_co_sited_vf_u900 = Condition(
    title='No co-sited VF U900',
    fn=lambda item, *args: not any([
        item.has_layer(LAYER_VF_U9_F8),
        item.has_layer(LAYER_VF_U9_F9)
    ])
)
no_co_sited_vf_u2100 = Condition(
    title='No co-sited VF U2100',
    fn=lambda item, *args: not any([
        item.has_layer(LAYER_VF_U21_F5),
        item.has_layer(LAYER_VF_U21_F6)
    ])
)


################################################################################
# sectorisation
################################################################################


def in_sectors_condition(sectors):
    return Condition(
        title=f'Is sector {",".join([str(x) for x in sectors])}',
        fn=lambda item, *args: item.sector_id in sectors
    )


def not_in_sectors_condition(sectors):
    return Condition(
        title=f'Is not sector {",".join([str(x) for x in sectors])}',
        fn=lambda item, *args: item.sector_id not in sectors
    )


SECTORS_123 = (1, 2, 3)
SECTORS_456 = (4, 5, 6)
SECTORS_789 = (7, 8, 9)
SECTORS_ABC = (10, 11, 12)
SECTORS_147 = (1, 4, 7)
SECTORS_258 = (2, 5, 8)
SECTORS_369 = (3, 6, 9)
SECTORS_14 = (1, 4)
SECTORS_25 = (2, 5)
SECTORS_36 = (3, 6)


is_sector_123 = in_sectors_condition(SECTORS_123)
is_not_sector_123 = not_in_sectors_condition(SECTORS_123)

is_sector_456 = in_sectors_condition(SECTORS_456)
is_not_sector_456 = not_in_sectors_condition(SECTORS_456)

is_sector_789 = in_sectors_condition(SECTORS_789)
is_not_sector_789 = not_in_sectors_condition(SECTORS_789)

is_sector_ABC = in_sectors_condition(SECTORS_ABC)
is_not_sector_ABC = not_in_sectors_condition(SECTORS_ABC)

is_sector_1 = in_sectors_condition((1,))
is_sector_2 = in_sectors_condition((2,))
is_sector_3 = in_sectors_condition((3,))


is_sector_147 = in_sectors_condition(SECTORS_147)
is_not_sector_147 = not_in_sectors_condition(SECTORS_147)

is_sector_258 = in_sectors_condition(SECTORS_258)
is_not_sector_258 = not_in_sectors_condition(SECTORS_258)

is_sector_369 = in_sectors_condition(SECTORS_369)
is_not_sector_369 = not_in_sectors_condition(SECTORS_369)


is_sector_14 = in_sectors_condition(SECTORS_14)
is_not_sector_14 = not_in_sectors_condition(SECTORS_14)

is_sector_25 = in_sectors_condition(SECTORS_25)
is_not_sector_25 = not_in_sectors_condition(SECTORS_25)

is_sector_36 = in_sectors_condition(SECTORS_36)
is_not_sector_36 = not_in_sectors_condition(SECTORS_36)


################################################################################
# site scenario
################################################################################
is_small_cell = Condition(
    title='Is small cell', fn=lambda item, *args: item.is_small_cell
)
is_not_small_cell = Condition(
    title='Is not small cell', fn=lambda item, *args: not item.is_small_cell
)
is_micro_cell = Condition(
    title='Is micro cell', fn=lambda item, *args: item.is_micro_cell
)
is_macro_cell = Condition(
    title='Is macro cell', fn=lambda item, *args: item.is_macro_cell
)
is_nbiot = Condition(
    title='Is NBIoT cell', fn=lambda item, *args: item.is_nbiot
)
is_not_nbiot = Condition(
    title='Is not NBIoT cell', fn=lambda item, *args: not item.is_nbiot
)

vf_nbiot_in_lnbts = Condition(
    title='VF NBIoT in LNBTS',
    fn=lambda item, *args: item.has_layer(LAYER_VF_IOT)
)
vf_nbiot_not_in_lnbts = Condition(
    title='VF NBIoT not in LNBTS',
    fn=lambda item, *args: not item.has_layer(LAYER_VF_IOT)
)


is_rc1 = Condition(
    title='Is RC1', fn=lambda item, *args: item.ems == EMS_NOK1
)

is_rc2 = Condition(
    title='Is RC2', fn=lambda item, *args: item.ems == EMS_NOK2
)

is_rc3 = Condition(
    title='Is RC3', fn=lambda item, *args: item.ems == EMS_NOK3
)
is_not_rc3 = Condition(
    title='Is not RC3',
    fn=lambda item, *args: item.ems != EMS_NOK3
)

is_rc4 = Condition(
    title='Is RC4', fn=lambda item, *args: item.ems == EMS_NOK4
)

vf_co_sited = Condition(
    title='VF co-sited in CSR',
    fn=lambda item, *args: any([item.has_layer(layer) for layer in LAYERS_VF])
)
no_vf_co_sited = Condition(
    title='VF not co-sited in CSR',
    fn=lambda item, *args: not any([
        item.has_layer(layer)for layer in LAYERS_VF
    ])
)


################################################################################
# carrier counts/configs
################################################################################

no_more_than_one_non_l2300_band_in_node = Condition(
    title='L2300 with only one other band',
    fn=lambda item, *args: cmplx.no_more_than_one_other_band_in_node(
        item, L2300)
)

more_than_one_l2300_band_in_node = Condition(
    title='L2300 with more than one other band',
    fn=lambda item, *args: cmplx.more_than_one_other_band_in_node(
        item, L2300)
)

both_operators_with_one_carrier_in_lnbts = Condition(
    title='Both operators with one carrier in LNBTS',
    fn=lambda item, *args: cmplx.both_operators_with_one_carrier_in_node(item)
)

either_operator_with_more_than_one_carrier_in_lnbts = Condition(
    title='Either operator with more than one carrier in LNBTS',
    fn=lambda item,
    *args: cmplx.either_operator_with_more_than_one_carrier_in_node(item)
)

# TODO: verify
no_more_than_one_tef_fdd_carrier_in_lnbts = Condition(
    title='No more than one TEF FDD carrier in LNBTS',
    fn=lambda item,
    *args: cmplx.no_more_than_n_fdd_cells_in_node(item, TEFUK, 1)
)

# TODO: verify
no_more_than_one_tef_tdd_carrier_in_lnbts = Condition(
    title='No more than one TEF TDD carrier in LNBTS',
    fn=lambda item,
    *args: cmplx.no_more_than_n_tdd_cells_in_node(item, TEFUK, 1)
)

# TODO: verify
no_more_than_one_vf_fdd_carrier_in_lnbts = Condition(
    title='No more than one VF FDD carrier in LNBTS',
    fn=lambda item,
    *args: cmplx.no_more_than_n_fdd_cells_in_node(item, VFUK, 1)
)

no_more_than_one_carrier_per_operator = Condition(
    title='No more than one carrier per operator',
    fn=lambda item, *args: cmplx.no_more_than_one_carrier_per_operator(item)
)

more_than_one_carrier_per_operator = Condition(
    title='More than one carrier per operator',
    fn=lambda item, *args: cmplx.more_than_one_carrier_per_operator(item)
)

fewer_than_three_non_l2300_carriers_in_lnbts = Condition(
    title='Fewer than 3 non-L2300 carriers in LNBTS',
    fn=lambda item,
    *args: cmplx.no_more_than_n_other_band_in_node(item, L2300, 2)
)
more_than_two_non_l2300_carriers_in_lnbts = Condition(
    title='More than 2 non-L2300 carriers in LNBTS',
    fn=lambda item,
    *args: cmplx.more_than_n_other_band_in_node(item, L2300, 2)
)

fewer_than_three_vf_carriers_in_lnbts = Condition(
    title='Fewer than 3 VF carriers in LNBTS',
    fn=lambda item,
    *args: cmplx.no_more_than_n_vf_carriers_in_node(item, 2)
)
three_vf_carriers_in_lnbts = Condition(
    title='3 VF carriers in LNBTS',
    fn=lambda item,
    *args: all([
        cmplx.more_than_n_vf_carriers_in_node(item, 2),
        cmplx.no_more_than_n_vf_carriers_in_node(item, 3)
    ])
)

two_non_l2300_carriers_in_csr = Condition(
    title='2 non-L2300 carriers in CSR',
    fn=lambda item,
    *args: all([
        cmplx.more_than_n_other_band_in_node(item, L2300, 1),
        cmplx.no_more_than_n_other_band_in_node(item, L2300, 2)
    ])
)
three_non_l2300_carriers_in_csr = Condition(
    title='3 non-L2300 carriers in CSR',
    fn=lambda item,
    *args: all([
        cmplx.more_than_n_other_band_in_node(item, L2300, 2),
        cmplx.no_more_than_n_other_band_in_node(item, L2300, 3)
    ])
)

two_vf_fdd_carriers_in_csr = Condition(
    title='2 VF FDD carriers in CSR',
    fn=lambda item,
    *args: all([
        cmplx.more_than_n_vf_fdd_carriers_in_site(item, 1),
        cmplx.no_more_than_n_vf_fdd_carriers_in_site(item, 2)
    ])
)
three_vf_fdd_carriers_in_csr = Condition(
    title='3 VF FDD carriers in CSR',
    fn=lambda item,
    *args: all([
        cmplx.more_than_n_vf_fdd_carriers_in_site(item, 2),
        cmplx.no_more_than_n_vf_fdd_carriers_in_site(item, 3)
    ])
)

one_tef_carrier_in_lnbts = Condition(
    title='1 TEF carrier in LNBTS',
    fn=lambda item,
    *args: all([
        cmplx.more_than_n_tef_carriers_in_node(item, 0),
        cmplx.no_more_than_n_tef_carriers_in_node(item, 1)
    ])
)
more_than_one_tef_carrier_in_lnbts = Condition(
    title='More than 1 TEF carrier in LNBTS',
    fn=lambda item,
    *args: cmplx.more_than_n_tef_carriers_in_node(item, 1)
)

one_tef_carrier_in_csr = Condition(
    title='1 TEF carrier in CSR',
    fn=lambda item,
    *args: all([
        cmplx.more_than_n_tef_carriers_in_site(item, 0),
        cmplx.no_more_than_n_tef_carriers_in_site(item, 1)
    ])
)
more_than_one_tef_carrier_in_csr = Condition(
    title='More than 1 TEF carrier in CSR',
    fn=lambda item,
    *args: cmplx.more_than_n_tef_carriers_in_site(item, 1)
)

one_vf_carrier_in_lnbts = Condition(
    title='1 VF carrier in LNBTS',
    fn=lambda item,
    *args: all([
        cmplx.more_than_n_vf_carriers_in_node(item, 0),
        cmplx.no_more_than_n_vf_carriers_in_node(item, 1)
    ])
)
more_than_one_vf_carrier_in_lnbts = Condition(
    title='More than 1 VF carrier in LNBTS',
    fn=lambda item,
    *args: cmplx.more_than_n_vf_carriers_in_node(item, 1)
)

one_vf_carrier_in_csr = Condition(
    title='1 VF carrier in CSR',
    fn=lambda item,
    *args: all([
        cmplx.more_than_n_vf_carriers_in_site(item, 0),
        cmplx.no_more_than_n_vf_carriers_in_site(item, 1)
    ])
)
more_than_one_vf_carrier_in_csr = Condition(
    title='More than 1 VF carrier in CSR',
    fn=lambda item,
    *args: cmplx.more_than_n_vf_carriers_in_site(item, 1)
)


single_tdd_carrier_in_lnbts = Condition(
    title='Single TDD carrier in LNBTS',
    fn=lambda item,
    *args: all([
        cmplx.more_than_n_tef_tdd_carriers_in_site(item, 0),
        cmplx.no_more_than_n_tef_carriers_in_node(item, 1)
    ])
)

dual_tdd_carrier_in_lnbts = Condition(
    title='Dual TDD carrier in LNBTS',
    fn=lambda item,
    *args: all([
        cmplx.more_than_n_tef_tdd_carriers_in_site(item, 1),
        cmplx.no_more_than_n_tef_carriers_in_node(item, 2)
    ])
)


one_tef_carrier_in_csr = Condition(
    title='1 TEF carrier in CSR',
    fn=lambda item,
    *args: all([
        cmplx.more_than_n_tef_carriers_in_site(item, 0),
        cmplx.no_more_than_n_tef_carriers_in_site(item, 1)
    ])
)
more_than_one_tef_carrier_in_csr = Condition(
    title='More than 1 TEF carrier in CSR',
    fn=lambda item,
    *args: cmplx.more_than_n_tef_carriers_in_site(item, 1)
)


no_more_than_two_tef_carriers_in_lnbts = Condition(
    title='No more than 2 TEF carriers in LNBTS',
    fn=lambda item,
    *args: all([
        cmplx.more_than_n_tef_carriers_in_node(item, 0),
        cmplx.no_more_than_n_tef_carriers_in_node(item, 2)
    ])
)
more_than_two_tef_carriers_in_lnbts = Condition(
    title='More than 2 TEF carriers in LNBTS',
    fn=lambda item,
    *args: cmplx.more_than_n_tef_carriers_in_node(item, 2)
)


no_more_than_two_tef_carriers_in_csr = Condition(
    title='No more than 2 TEF carriers in CSR',
    fn=lambda item,
    *args: all([
        cmplx.more_than_n_tef_carriers_in_site(item, 0),
        cmplx.no_more_than_n_tef_carriers_in_site(item, 2)
    ])
)
more_than_two_tef_carriers_in_csr = Condition(
    title='More than 2 TEF carriers in CSR',
    fn=lambda item,
    *args: cmplx.more_than_n_tef_carriers_in_site(item, 2)
)


no_more_than_two_vf_carriers_in_lnbts = Condition(
    title='No more than 2 VF carriers in LNBTS',
    fn=lambda item,
    *args: all([
        cmplx.more_than_n_vf_carriers_in_node(item, 0),
        cmplx.no_more_than_n_vf_carriers_in_node(item, 2)
    ])
)
more_than_two_vf_carriers_in_lnbts = Condition(
    title='More than 2 VF carriers in LNBTS',
    fn=lambda item,
    *args: cmplx.more_than_n_vf_carriers_in_node(item, 2)
)


no_more_than_two_vf_carriers_in_csr = Condition(
    title='No more than 2 VF carriers in CSR',
    fn=lambda item,
    *args: all([
        cmplx.more_than_n_vf_carriers_in_site(item, 0),
        cmplx.no_more_than_n_vf_carriers_in_site(item, 2)
    ])
)
more_than_two_vf_carriers_in_csr = Condition(
    title='More than 2 VF carriers in CSR',
    fn=lambda item,
    *args: cmplx.more_than_n_vf_carriers_in_site(item, 2)
)

single_carrier_csr = Condition(
    title='Single carrier in CSR',
    fn=lambda item, *args: cmplx.single_carrier_in_site(item)
)

multiple_carriers_in_csr = Condition(
    title='Multiple carriers in CSR',
    fn=lambda item, *args: cmplx.multiple_carriers_in_site(item)
)


################################################################################
# fdd/tdd config
################################################################################

is_fdd = Condition(
    title='Is FDD', fn=lambda item, *args: item.is_fdd
)
is_not_fdd = Condition(
    title='Is not FDD',
    fn=lambda item, *args: not item.is_fdd
)

is_tdd = Condition(
    title='Is TDD', fn=lambda item, *args: item.is_tdd
)
is_not_tdd = Condition(
    title='Is not TDD',
    fn=lambda item, *args: not item.is_tdd
)

fdd_and_tdd_in_single_logical_node = Condition(
    title='FDD and TDD are contained in single logical BTS',
    fn=lambda item, *args: cmplx.fdd_and_tdd_in_single_logical_node(item)
)
fdd_and_tdd_not_in_single_logical_node = Condition(
    title='FDD and TDD are not contained in single logical BTS',
    fn=lambda item, *args: not cmplx.fdd_and_tdd_in_single_logical_node(item)
)

only_tdd_in_lnbts = Condition(
    title='Only TDD cells in LNBTS',
    fn=lambda item, *args: all([
        not cmplx.any_fdd_cells_in_node(item),
        cmplx.any_tdd_cells_in_node(item)
    ])
)

not_only_tdd_in_lnbts = Condition(
    title='Not only TDD cells in LNBTS',
    fn=lambda item, *args: not all([
        not cmplx.any_fdd_cells_in_node(item),
        cmplx.any_tdd_cells_in_node(item)
    ])
)

only_fdd_in_lnbts = Condition(
    title='Only FDD cells in LNBTS',
    fn=lambda item, *args: all([
        cmplx.any_fdd_cells_in_node(item),
        not cmplx.any_tdd_cells_in_node(item)
    ])
)


any_fdd_cells_in_node = Condition(
    title='Any FDD cells in LNBTS',
    fn=lambda item, *args: cmplx.any_fdd_cells_in_node(item)
)
any_tdd_cells_in_node = Condition(
    title='Any TDD cells in LNBTS',
    fn=lambda item, *args: cmplx.any_tdd_cells_in_node(item)
)

fdd_or_tdd_with_nr5g = Condition(
    title='FDD BTS or TDD BTS with co-sited NR3400/NR3700',
    fn=lambda item,
    *args: any([
        item.is_fdd,
        all([
            item.is_tdd,
            any([
                item.has_layer(LAYER_TEF_N34),
                item.has_layer(LAYER_TEF_N37)
            ])
        ])
    ])
)

tdd_without_nr5g = Condition(
    title='BTS without co-sited NR3400/NR3700',
    fn=lambda item,
    *args:
        all([
            item.is_tdd,
            not cmplx.co_sited_nr5g_macro_site(item),
            not cmplx.co_sited_nr5g_small_cell(item)
        ])
)


l700_fdd_in_csr = Condition(
    title='TEF L700 FDD in CSR',
    fn=lambda item,
    *args: item.has_layer(LAYER_TEF_L7)
)
l700_fdd_not_in_csr = Condition(
    title='TEF L700 FDD not in CSR',
    fn=lambda item,
    *args: not item.has_layer(LAYER_TEF_L7)
)


l2600_fdd_in_csr = Condition(
    title='VF L2600 FDD in CSR',
    fn=lambda item,
    *args: item.has_layer(LAYER_VF_L26)
)
l2600_fdd_not_in_csr = Condition(
    title='VF L2600 not in CSR',
    fn=lambda item,
    *args: not item.has_layer(LAYER_VF_L26)
)


################################################################################
# mimo config
################################################################################

is_mimo_2x2 = Condition(title='Is MIMO 2x2',
                        fn=lambda item, *args: item.is_mimo_2x2)

is_mimo_4x4 = Condition(title='Is MIMO 4x4',
                        fn=lambda item, *args: item.is_mimo_4x4)

is_mimo_4x2 = Condition(title='Is MIMO 4x2',
                        fn=lambda item, *args: item.is_mimo_4x2)

is_mimo_8x8 = Condition(title='Is MIMO 8x8',
                        fn=lambda item, *args: item.is_mimo_8x8)

is_not_mimo_8x8 = Condition(title='Is not MIMO 8x8',
                            fn=lambda item, *args: not item.is_mimo_8x8)

is_mimo_disabled = Condition(title='Is MIMO disabled',
                             fn=lambda item, *args: item.is_mimo_disabled)

is_mimo_enabled = Condition(title='Is MIMO enabled',
                            fn=lambda item, *args: any([
                                item.is_mimo_2x2,
                                item.is_mimo_4x4,
                                item.is_mimo_4x2,
                                item.is_mimo_8x8
                            ]))

################################################################################
################################################################################

is_dss = Condition(
    title='DSS between 4G & 5G co-sited bands',
    fn=lambda item, *args: item.is_dss
)
is_not_dss = Condition(
    title='No DSS',
    fn=lambda item, *args: not item.is_dss
)

is_dss_cell = Condition(
    title='Is DSS cell', fn=lambda item, *args: item.is_dss_cell
)
is_not_dss_cell = Condition(
    title='Is not DSS cell',
    fn=lambda item, *args: not item.is_dss_cell
)

lnbts_actInterEnbDLCAggr_enabled = Condition(
    title='LNBTS has actInterEnbDLCAggr enabled',
    fn=lambda item, *args: cmplx.lnbts_actinterenbdlcaggr_enabled(item, L2300)
)

lnbts_actInterEnbDLCAggr_disabled = Condition(
    title='LNBTS has actInterEnbDLCAggr disabled',
    fn=lambda item, *
    args: not cmplx.lnbts_actinterenbdlcaggr_enabled(item, L2300)
)

is_vfuk_or_tefuk_l18_l23 = Condition(
    title='Is VF UK, or TEF UK L800 or L2300',
    fn=lambda item, *args: any({
        item.is_vfuk,
        all([
            item.is_tefuk,
            item.band() in (L800, L2300)
        ])
    })
)

is_airscale = Condition(
    title='Is Airscale', fn=lambda item, *args: item.is_airscale
)
is_not_airscale = Condition(
    title='Is not Airscale',
    fn=lambda item, *args: not item.is_airscale
)

is_flexi = Condition(
    title='Is Flexi', fn=lambda item, *args: item.is_flexi
)
is_not_flexi = Condition(
    title='Is not Flexi',
    fn=lambda item, *args: not item.is_flexi
)

is_flexi_f = Condition(
    title='Is Flexi FSMF', fn=lambda item, *args: item.is_flexi_f
)
is_not_flexi_f = Condition(
    title='Is not Flexi FSMF',
    fn=lambda item, *args: not item.is_flexi_f
)

is_flexi_e = Condition(
    title='Is Flexi FSME', fn=lambda item, *args: item.is_flexi_e
)
is_not_flexi_e = Condition(
    title='Is not Flexi FSME',
    fn=lambda item, *args: not item.is_flexi_e
)

lnbts_rule_1b = Condition(
    title='Rule LNBTS 7B',
    fn=lambda item,
    *args: any([
        cmplx.either_operator_with_more_than_one_carrier_in_node(item),
        all([
            cmplx.both_operators_with_one_carrier_in_node(item),
            cmplx.lnbts_actinterenbdlcaggr_enabled(item, L2300)
        ])
    ])
)

lnbts_rule_7d = Condition(
    title='RULE LNBTS 7C',
    fn=lambda item,
    *args: all([
        cmplx.both_operators_with_one_carrier_in_node(item),
        cmplx.lnbts_actinterenbdlcaggr_enabled(item, L2300)
    ])
)


single_earfcn_in_antenna_line = Condition(
    title='Single EARFCN in antenna line',
    fn=lambda item,
    *args: cmplx.single_earfcn_in_antenna_line(item)
)
two_earfcn_in_antenna_line = Condition(
    title='Two EARFCN in antenna line',
    fn=lambda item,
    *args: cmplx.two_earfcn_in_antenna_line(item)
)
# TODO: how to determine this?
three_earfcn_in_antenna_line = Condition(
    title='Three EARFCN in antenna line',
    fn=lambda item,
    *args: False
)

all_tef_cells_in_single_node = Condition(
    title='All TEF cells on a single system module',
    fn=lambda item,
    *args: cmplx.all_tef_cells_in_single_node(item)
)

all_vf_cells_in_single_node = Condition(
    title='All VF cells on a single system module',
    fn=lambda item,
    *args: cmplx.all_vf_cells_in_single_node(item)
)

tef_or_vf_cells_in_multiple_nodes = Condition(
    title='TEF or VF cells on multiple system modules',
    fn=lambda item,
    *args: any([
        not cmplx.all_tef_fdd_cells_in_single_node(item),
        not cmplx.all_vf_fdd_cells_in_single_node(item)
    ])
)

vf_backhaul = Condition(
    title='VF Backhaul',
    fn=lambda item,
    *args: cmplx.trs_qosvf(item)
)

not_vf_backhaul = Condition(
    title='Not VF Backhaul',
    fn=lambda item,
    *args: not cmplx.trs_qosvf(item)
)


any_cell_has_5g_anchor = Condition(
    title='Any cell has 5G anchor',
    fn=lambda item,
    *args: cmplx.any_cell_has_nr5g_relationship(item)
)
no_cell_has_5g_anchor = Condition(
    title='No cell has 5G anchor',
    fn=lambda item,
    *args: not cmplx.any_cell_has_nr5g_relationship(item)
)

any_cell_in_sector_has_5g_relationship = Condition(
    title='Any cell in sector has 5G relationship',
    fn=lambda item,
    *args: cmplx.any_cell_has_nr5g_relationship(item)
)
no_cell_in_sector_has_5g_relationship = Condition(
    title='No cell in sector has 5G relationship',
    fn=lambda item,
    *args: not cmplx.any_cell_has_nr5g_relationship(item)
)

one_sector_in_lnbts = Condition(
    title='One sector in LNBTS',
    fn=lambda item, *args: cmplx.number_of_sectors(item) == 1
)

more_than_one_sector_in_lnbts = Condition(
    title='More than one sector in LNBTS',
    fn=lambda item, *args: cmplx.number_of_sectors(item) > 1
)

l900_co_sited = Condition(
    title='L900 is co-sited',
    fn=lambda item, *args: item.has_layer(LAYER_TEF_L9)
)

l900_not_co_sited = Condition(
    title='L900 is not co-sited',
    fn=lambda item, *args: not item.has_layer(LAYER_TEF_L9)
)

l700_co_sited = Condition(
    title='L700 is co-sited',
    fn=lambda item, *args: item.has_layer(LAYER_TEF_L7)
)

l700_not_co_sited = Condition(
    title='L700 is not co-sited',
    fn=lambda item, *args: not item.has_layer(LAYER_TEF_L7)
)

tef_l2100_4tx_and_l800 = Condition(
    title='TEF L2100 4TX MIMO and L800',
    fn=lambda item, *args:
    all([
        any([
            cmplx.has_band_with_mimo(item, L2100, MIMO_TYPES[MIMO4X4]),
            cmplx.has_band_with_mimo(item, L2100, MIMO_TYPES[MIMO4X2])
        ]),
        item.has_layer(LAYER_TEF_L8)
    ])
)

tef_l2100_1tx_2tx_and_l800 = Condition(
    title='TEF L2100 1/2TX MIMO and L800',
    fn=lambda item, *args:
    all([
        any([
            cmplx.has_band_with_mimo(item, L2100, MIMO_TYPES[MIMO2X2]),
            cmplx.has_band_with_mimo(item, L2100, MIMO_TYPES[MIMO_DISABLED])
        ]),
        item.has_layer(LAYER_TEF_L8)
    ])
)

tef_l800_l1800_not_l2100 = Condition(
    title='TEF L1800 and L800 but not L2100',
    fn=lambda item, *args:
    all([
        item.has_layer(LAYER_TEF_L18),
        item.has_layer(LAYER_TEF_L8),
        not item.has_layer(LAYER_TEF_L21)
    ])
)

tef_l800_l900 = Condition(
    title='TEF L800 and L900 only',
    fn=lambda item, *args:
    all([
        item.has_layer(LAYER_TEF_L8),
        item.has_layer(LAYER_TEF_L9)
    ])
)

tef_two_carrier_tdd_4tx = Condition(
    title='TEF 2-carrier TDD 4TX MIMO',
    fn=lambda item, *args:
    any([
        cmplx.has_band_with_mimo(item, L2300, MIMO_TYPES[MIMO4X4]),
        cmplx.has_band_with_mimo(item, L2300, MIMO_TYPES[MIMO4X2])
    ]),
)

tef_two_carrier_tdd_1tx_2tx = Condition(
    title='TEF 2-carrier TDD 1/2TX MIMO',
    fn=lambda item, *args:
    any([
        cmplx.has_band_with_mimo(item, L2300, MIMO_TYPES[MIMO2X2]),
        cmplx.has_band_with_mimo(item, L2300, MIMO_TYPES[MIMO_DISABLED])
    ]),
)

# TODO: how to figure this out?  HW reference...?
cpri_iq_compression_enabled = Condition(
    title='CPRI IQ compression enabled',
    fn=lambda item, *args: False
)
cpri_iq_compression_disabled = Condition(
    title='CPRI IQ compression disabled',
    fn=lambda item, *args: True
)

lnrelgnbcell_1a = Condition(
    title='LNRELGNBCELL Rule 1a',
    fn=lambda item, *args: all([
        item.is_tefuk,
        any([
            all([
                item.is_macro_cell,
                cmplx.co_sited_nr5g_macro_site(item)
            ]),
            all([
                item.has_layer(LAYER_TEF_L8),
                item.has_layer(LAYER_TEF_L18),
                cmplx.co_sited_nr5g_small_cell(item)
            ])
        ]),
        any([
            item.is_fdd,
            all([
                item.is_tdd,
                any([
                    item.has_layer(LAYER_TEF_N34),
                    item.has_layer(LAYER_TEF_N37)
                ])
            ])
        ])
    ])
)

lnrelgnbcell_1g = Condition(
    title='LNRELGNBCELL Rule 1a',
    fn=lambda item, *args: all([
        item.is_vfuk,
        cmplx.co_sited_vf_nr5g_site(item)
    ])
)


l2300_with_2x2_mimo = Condition(
    title='L2300 cells with 2x2 MIMO',
    fn=lambda item,
    *args: cmplx.node_has_band_with_mimo_type(item, L2300, MIMO2X2)
)


l2300_with_1x_2x_mimo = Condition(
    title='L2300 cells with 1x/2x MIMO',
    fn=lambda item,
    *args: any([
        cmplx.node_has_band_with_mimo_type(item, L2300, MIMO2X2),
        cmplx.node_has_band_with_mimo_type(item, L2300, MIMO_DISABLED)
    ])
)


l2300_with_4x_mimo = Condition(
    title='L2300 cells with 4x MIMO',
    fn=lambda item,
    *args: any([
        cmplx.node_has_band_with_mimo_type(item, L2300, MIMO4X2),
        cmplx.node_has_band_with_mimo_type(item, L2300, MIMO4X4)
    ])
)

tef_u9_f3_co_sited = Condition(
    title='TEF U900 F3 is co-sited',
    fn=lambda item, *args: item.has_layer(LAYER_TEF_U9_F3)
)

tef_u9_f3_not_co_sited = Condition(
    title='TEF U900 F3 is not co-sited',
    fn=lambda item, *args: not item.has_layer(LAYER_TEF_U9_F3)
)

tef_u9_f4_co_sited = Condition(
    title='TEF U900 F4 is co-sited',
    fn=lambda item, *args: item.has_layer(LAYER_TEF_U9_F4)
)

tef_u9_f4_not_co_sited = Condition(
    title='TEF U900 F4 is not co-sited',
    fn=lambda item, *args: not item.has_layer(LAYER_TEF_U9_F4)
)

vf_u9_co_sited = Condition(
    title='VF U900 is co-sited',
    fn=lambda item, *args: any([
        item.has_layer(LAYER_VF_U9_F8),
        item.has_layer(LAYER_VF_U9_F9)
    ])
)

vf_u9_not_co_sited = Condition(
    title='VF U900 is not co-sited',
    fn=lambda item, *args: not any([
        item.has_layer(LAYER_VF_U9_F8),
        item.has_layer(LAYER_VF_U9_F9)
    ])
)


#TODO: define condition for SA NR5G...
co_sited_nr5g_standalone = Condition(
    title='Co-sited NR5G standalone',
    fn=lambda item, *args: False
)

no_co_sited_nr5g_standalone = Condition(
    title='Co-sited NR5G standalone',
    fn=lambda item, *args: True
)
