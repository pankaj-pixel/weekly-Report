import functools
import logging

import common.core.metadata as core_constants
import common.customers.tefuk.constants as constants
from common.core.basestation import Site
from common.customers.tefuk.ciq.ciq import CIQSiteCellRow
from common.customers.tefuk.qcode import NokiaLte
from common.utils.convert import on_bits

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)


class MockLNBTSRuleSet:
    pass


RULES = {
    'LNBTS': MockLNBTSRuleSet
}

schema = {}
core_schema = {}
nokia_schema = {}
radio_rules = {}


class RadioDataLte:
    def __init__(self, site: Site):
        self.site = site
        self.databuild_items = self._databuild_items()
        # logger.debug(f'Instantiated the Site Databuild object...')
        # logger.debug(f'LteDatabuild: {self.databuild_items}')

    def _databuild_items(self):
        items = (
            (node.id, [
                component.databuild for component in node.components
                if component.databuild.TYPE != 'transport'])
            for node in self.site.nodes
        )
        return tuple(items)

    def _filter_items(self, conditions):
        pass

    def cell_ids(self, node_id=None, operator=65535):
        cells = self.cells(node_id=node_id, operator=operator)
        cell_ids = (cell.cell_id for cell in cells)
        return tuple(cell_ids)

    def node_ids(self, operator=65535):
        node_ids = {
            item[0] for item in self.databuild_items
            for databuild in item[1]
            if databuild.operator & operator > 0
        }
        return tuple(node_ids)

    def sectors(self, node_id=None, operator=65535):
        cells = self.cells(node_id=node_id, operator=operator)
        sectors = {x.sector_id for x in cells}
        return tuple(sectors)

    def other_cells(self, node_id=None, cell_id=-1, operator=65535):
        cells = self.cells(node_id=node_id, operator=operator)
        cells = (cell for cell in cells if cell.cell_id != cell_id)
        return tuple(cells)

    def cells_by_band(self, node_id, band):
        cells = self.cells(node_id=node_id, band=band)
        return tuple(cells)

    def fdd_cells(self, node_id=None, operator=65535):
        cells = self.cells(node_id=node_id, operator=operator)
        cells = (cell for cell in cells if cell.is_fdd)
        return tuple(cells)

    def tdd_cells(self, node_id=None, operator=65535):
        cells = self.cells(node_id=node_id, operator=operator)
        cells = (cell for cell in cells if cell.is_tdd)
        return tuple(cells)

    def unique_fdd_carriers(self, node_id=None, operator=65535):
        cells = self.cells(node_id=node_id, operator=operator)
        carriers = {cell.dl_earfcn for cell in cells if cell.is_fdd}
        return carriers

    def unique_tdd_carriers(self, node_id=None, operator=65535):
        cells = self.cells(node_id=node_id, operator=operator)
        carriers = {cell.dl_earfcn for cell in cells if cell.is_tdd}
        return carriers

    def unique_carriers(self, node_id=None, operator=65535):
        fdd_carriers = self.unique_fdd_carriers(node_id, operator)
        tdd_carriers = self.unique_tdd_carriers(node_id, operator)
        carriers = fdd_carriers.union(tdd_carriers)
        return carriers

    def bands(self, node_id=None, operator=None):
        cells = self.cells(node_id=node_id, operator=operator)

        bands = (cell.band() for cell in cells)
        bands = functools.reduce(lambda x, y: x | y, bands, 0)

        return bands

    def operator_cells(self, operator, node_id=None):
        cells = self.cells(node_id=node_id, operator=operator)
        return tuple(cells)

    def sectors_code(self, node_id=None, operator=None, band=None):
        cells = self.cells(node_id=node_id, operator=operator, band=band)

        sectors = tuple({cell.sector for cell in cells})
        sectors = sum(sectors)

        return sectors

    def _cells(self):
        cells = (
            databuild for item in self.databuild_items
            for databuild in item[1]
        )
        return tuple(cells)

    def cells(self, node_id=None, operator=None, band=None, carrier=None, sector=None):
        cells = self._cells()

        if node_id is not None:
            cells = tuple(filter(lambda x: x.site_id == node_id, cells))

        if operator is not None:
            cells = tuple(filter(lambda x: x.operator & operator > 0, cells))

        if band is not None:
            cells = tuple(filter(lambda x: x.band() == band, cells))

        if carrier is not None:
            cells = tuple(filter(lambda x: x.dl_earfcn == carrier, cells))

        if sector is not None:
            cells = tuple(filter(lambda x: x.sector_id == sector, cells))

        return tuple(cells)

    def transport(self):
        items = (
            (node.id, [
                component.databuild for component in node.components
                if component.databuild.TYPE == 'transport'])
            for node in self.site.nodes
        )
        return tuple(items)

    def operators(self, node_id=None, operator=65535):
        cells = self.cells(node_id=node_id, operator=operator)

        operators = (cell.operator for cell in cells)
        operators = functools.reduce(lambda x, y: x | y, operators, 0)

        return operators

    def band_mimo_types(self):
        cells = self.cells(operator=constants.TEFUK)
        _band_mimo_types = {(cell.band(), cell.mimo) for cell in cells}
        return _band_mimo_types


class RadioDataItemLte(CIQSiteCellRow):

    PARAMETER_MAP = {
        'enbname': ('enbName', 'GNBNAME'),
        'pci': ('phyCellId',),
        'cell_id': ('lncelId',),
        'cell_name': ('cellName',),
        'mrbtsid': ('mrbtsId',),
        'sector': (),
        'tac': ('tac',),
        'rsi': ('rootSeqIndex',),
        'site_name': ('btsName',),
        'mimo': ()
    }

    @property
    def id(self):
        return self._id

    @id.setter
    def id(self, value):
        self._id = value

    @property
    def id_par(self):
        if self._id_par is None:
            return None
        else:
            return self._id_par

    @id_par.setter
    def id_par(self, value):
        self._id_par = value

    @property
    def parameters(self):
        if self._parameters is None:
            return {}
        else:
            return self._parameters

    @parameters.setter
    def parameters(self, value):
        self._parameters = value

    def __init__(self, row_data):
        self.data = row_data
        self.site_databuild = None

    def __repr__(self):
        return (f'<RadioDataItemLte csr={self.csr} '
                f'site_id={self.site_id} cell_id={self.cell_id}>')

    def _add_parameter(self, par):
        self.parameters.update(par)

    def _remove_parameter(self, par):
        if par in self.parameters:
            del self.parameters[par]

    def _par_value_by_network_name(self, network_par):
        schema = self.schema()
        network_obj = schema.dump(self.parameters)
        value = network_obj.get(network_par, None)
        return value

    def _par_value_by_databuild_name(self, databuild_par):
        value = self.parameters.get(databuild_par, None)
        return value

    def _databuild_view(self):
        return self.parameters

    def _network_view(self):
        schema = self.schema()
        return schema.dump(self.parameters)

    def has_parameter(self, parameter):
        if parameter in self.network_view():
            return True
        if parameter in self.databuild_view():
            return True
        return False

    def _par_value(self, parameter):
        schema = self.schema()
        validated_pars = schema.dump(self.parameters)
        return validated_pars.get(parameter, None)

    @property
    def csr(self):
        csr_int = self.data.get('csr', None)
        if csr_int is not None:
            return f'{csr_int:06}'

        return None

    @property
    def site_id(self):
        return self.data.get('enodebid', None)

    @property
    def co_loc_site_id(self):
        if self.is_fdd:
            return self.data.get('coloc_tdd_enbid', None)

        if self.is_tdd:
            return self.data.get('coloc_fdd_enbid', None)

    @property
    def cell_id(self):
        return self.data.get('cell_id', None)

    @property
    def cell_type(self):
        return self.data.get('cell_type')

    def has_cell(self, cell_id):
        return cell_id in self.all_cells

    @property
    def trs_databuild(self):
        trs_data = {
            field: row[field] for row in self.parameters
            for field in row
            if field in schema.FL19_TRS_FIELDS
        }
        trs_data = {
            k: str(v) for k, v in trs_data.items()
            if v is not None
        }
        return trs_data

    def specifics(self, parameters):
        specifics = {}
        for abbr_name in parameters:
            specifics.update({
                abbr_name: self.date.get(abbr_name, '%%ERROR%%')
            })
        return specifics

    @property
    def operator(self):
        value = self.data.get('operator', None)
        return constants.OPERATOR_MAPPING[value]

    @property
    def operators(self):
        operators = {
            1: False,
            2: False
        }

        for carrier in constants.CARRIER_FIELDS_TEF_LTE.keys():
            if carrier in self.data:
                operators[1] = True
                break

        for carrier in constants.CARRIER_FIELDS_VF_LTE.keys():
            if carrier in self.data:
                operators[2] = True
                break

        return operators

    @property
    def system_module(self):
        qc = self.quantum_code
        smod = qc.system_module
        if smod in schema.QCODE_FLEXI_F_CODES:
            return nokia_schema.FLEXI_SYSTEM_MODULE_F
        elif smod in schema.QCODE_FLEXI_E_CODES:
            return nokia_schema.FLEXI_SYSTEM_MODULE_E
        elif smod in schema.QCODE_AIRSCALE_CODES:
            return nokia_schema.AIRSCALE_SYSTEM_MODULE_A
        else:
            return None

    @property
    def system_modules(self):
        qc = self.quantum_code
        smod = qc.system_module
        if smod == '6':
            return (nokia_schema.FLEXI_SYSTEM_MODULE_F, )
        elif smod == '7':
            return (nokia_schema.FLEXI_SYSTEM_MODULE_F, ) * 2
        elif smod == '8':
            return (nokia_schema.FLEXI_SYSTEM_MODULE_F, ) * 3
        elif smod == '9':
            return (nokia_schema.FLEXI_SYSTEM_MODULE_F, ) * 4
        elif smod == '4':
            return (nokia_schema.FLEXI_SYSTEM_MODULE_E, )
        elif smod == '5':
            return (nokia_schema.FLEXI_SYSTEM_MODULE_E, ) * 2
        elif smod in ['A', '1']:
            return nokia_schema.AIRSCALE_SYSTEM_MODULE_A
        elif smod in ['B', '2']:
            return (nokia_schema.AIRSCALE_SYSTEM_MODULE_A, ) * 2
        else:
            return (None, )

    @property
    def sector_id(self):
        return int(self.data.get('sector', None))

    @property
    def sector(self):
        return constants.SECTORS[self.sector_id]

    def sectors(self, operator=65535, band=65535):
        qc = self.quantum_code
        return qc.supported_sectors(band=band)

    def band(self, cell_id=None):
        band_indicator = self.band_indicator(cell_id)
        band = constants.CELL_BANDS[band_indicator]
        return band

    def bands(self, op=None):
        if op is None:
            operator = self.operator
        else:
            operator = op
        bands = 0

        if operator & constants.TEFUK > 0:
            for carrier, band in constants.CARRIER_FIELDS_TEF_LTE.items():
                if self.has_layer(carrier):
                    bands |= band
        if operator & constants.VFUK > 0:
            for carrier, band in constants.CARRIER_FIELDS_VF_LTE.items():
                if self.has_layer(carrier):
                    bands |= band
        return bands

    def band_count(self, op=None):
        bands = self.bands(op=op)
        return on_bits(bands)

    def has_band(self, band, op=None):
        bands = self.bands(op=op)
        return bands & band > 0

    @property
    def band_summary(self):
        operators = {
            1: 0,
            2: 0,
            4: 0,
            8: 0,
            16: 0,
            32: 0,
        }

        for operator in range(1, 3):
            bands = 0
            if operator == constants.TEFUK:
                for carrier, band in constants.CARRIER_FIELDS_TEF_LTE.items():
                    if self.has_layer(carrier):
                        bands |= band
                operators[operator] = bands
            elif operator == constants.VFUK:
                for carrier, band in constants.CARRIER_FIELDS_VF_LTE.items():
                    if self.has_layer(carrier):
                        bands |= band
                operators[operator] = bands
        return operators

    @property
    def ems(self):
        return self.data.get('oss', None)

    @property
    def bandwidth(self):
        earfcn = self.dl_earfcn
        bw = constants.EARFCN_BW.get(earfcn, 0)
        return bw

    @property
    def dl_earfcn(self):
        earfcn = self.data.get('earfcn', None)
        if earfcn is None:
            band = self.band()
            indicator = self.band_indicator()
            logger.warning(
                f'Field "EARFCN" is empty: using rules for '
                f'indicator={indicator}, band={band}'
            )
            if self.is_tefuk:
                earfcn = constants.CARRIERS_TEF.get((indicator, band), None)
            if self.is_vfuk:
                earfcn = constants.CARRIERS_VF.get((indicator, band), None)
            logger.info(f'earcfn by rule= {earfcn}')

        return earfcn

    @property
    def mimo(self):
        mimo_type = self.data.get('mimo', None)
        return constants.MIMO_TYPES.get(mimo_type, constants.MIMO_DISABLED)

    @property
    def quantum_code(self):
        qcode = self.data.get('kit_type', '')
        qc = NokiaLte(qcode)
        return qc

    def has_layer(self, layer):
        if layer in constants.LAYERS_ALL:
            return layer in self.data
        return False

    @property
    def layers(self):
        return [field for field in constants.LAYERS_ALL if field in self.data]

    @property
    def carrier_id(self):
        arfcn = self.dl_earfcn
        return constants.CARRIER_ID.get(arfcn, -1)

    @property
    def is_tefuk(self):
        return self.operator == constants.TEFUK

    @property
    def is_vfuk(self):
        return self.operator == constants.VFUK

    @property
    def is_airscale(self):
        qc = self.quantum_code
        return qc.platform() == constants.PLATFORM_AIRSCALE

    @property
    def is_flexi(self):
        qc = self.quantum_code
        return qc.platform() == constants.PLATFORM_FLEXI

    @property
    def is_flexi_e(self):
        qc = self.quantum_code
        return qc.system_module() in constants.QCODE_FLEXI_E_CODES

    @property
    def is_flexi_f(self):
        qc = self.quantum_code
        return qc.system_module() in constants.QCODE_FLEXI_F_CODES

    @property
    def tef_cell_list(self):
        return self.site_databuild.cell_ids(self.site_id, constants.TEFUK)

    @property
    def vf_cell_list(self):
        return self.site_databuild.cell_ids(self.site_id, constants.VFUK)

    @property
    def all_cells(self):
        return self.site_databuild.cell_ids(self.site_id)

    @property
    def is_l800(self):
        return self.band() == core_constants.L800

    @property
    def is_l900(self):
        return self.band() == core_constants.L900

    @property
    def is_l1800(self):
        return self.band() == core_constants.L1800

    @property
    def is_l2100(self):
        return self.band() == core_constants.L2100

    @property
    def is_l2300(self):
        return self.band() == core_constants.L2300

    @property
    def is_l2600(self):
        return self.band() == core_constants.L2600

    @property
    def is_l2100_5mhz(self):
        return self.is_l2100 and self.bandwidth == constants.BW5MHZ

    @property
    def is_l2100_10mhz(self):
        return self.is_l2100 and self.bandwidth == constants.BW10MHZ

    @property
    def is_l2100_15mhz(self):
        return self.is_l2100 and self.bandwidth == constants.BW15MHZ

    @property
    def is_l2300_c1(self):
        return self.is_l2300 and self.carrier_id == 1

    @property
    def is_l2300_c2(self):
        return self.is_l2300 and self.carrier_id == 2

    @property
    def is_mimo_disabled(self):
        return self.mimo == constants.MIMO_TYPES[constants.MIMO_DISABLED]

    @property
    def is_mimo_2x2(self):
        return self.mimo == constants.MIMO_TYPES[constants.MIMO2X2]

    @property
    def is_mimo_4x2(self):
        return self.mimo == constants.MIMO_TYPES[constants.MIMO4X2]

    @property
    def is_mimo_4x4(self):
        return self.mimo == constants.MIMO_TYPES[constants.MIMO4X4]

    @property
    def is_mimo_8x8(self):
        return self.mimo == constants.MIMO_TYPES[constants.MIMO8X8]

    @property
    def is_macro_cell(self):
        return self.cell_type == constants.LTEMACRO

    @property
    def is_small_cell(self):
        return self.cell_type == constants.SMALLCELL

    @property
    def is_micro_cell(self):
        return self.cell_type == constants.LTEMICRO

    @property
    def is_fdd(self):
        cell_id = str(self.cell_id)
        return int(cell_id[-1]) in (0, 2, 4, 5, 8)

    @property
    def is_tdd(self):
        cell_id = str(self.cell_id)
        return int(cell_id[-1]) in (6, 7)

    @property
    def tdd_carrier_count(self):
        if self.is_tdd:
            tdd_carriers = self.site_databuild.unique_tdd_carriers(
                self.site_id)
            return len(tdd_carriers)
        else:
            return 0

    @property
    def context(self):
        '''

        '''
        context = 0
        if self.is_fdd:
            if self.is_macro_cell:
                context = 1
            if self.is_small_cell:
                context = 4
            if self.is_micro_cell:
                context = 256
        if self.is_tdd:
            if self.is_macro_cell:
                context = 2
            if self.is_small_cell:
                context = 8
            if self.is_micro_cell:
                context = 512

        has_gnb = self.data.get('coloc_tdd_gnbid', self.data.get(
            'coloc_fdd_gnbid', None)) not in [None, '']
        # if self.operator == schema.TEFUK and self.has_layer('TEF_N34'):
        if self.operator == constants.TEFUK and has_gnb:
            context += 16

        # if self.operator == schema.VFUK and self.has_layer('VF_N34'):
        if self.operator == constants.VFUK and has_gnb:
            context += 16

        return context

    @property
    def co_loc_nr_site_id(self):
        return self.data.get('coloc_tdd_gnbid', self.data.get('coloc_fdd_gnbid', None))

    def band_indicator(self, cell_id=None):
        if cell_id is None:
            cell_id = self.cell_id
        return int(str(cell_id)[-1])

    def sector_indicator(self, cell_id=None):
        if cell_id is None:
            cell_id = self.cell_id
        return int(str(cell_id)[-2])

    @property
    def is_nbiot(self):
        return self.cell_id in (11, 21, 31)

    @property
    def is_l700(self):
        return self.band() == core_constants.L700

    def parameter_value(self, parameter_id):
        return self.data.get(parameter_id, '%%ERROR%%')

    @property
    def is_dss(self):
        layers = tuple(self.layers)
        return all([
            constants.LAYER_TEF_L7 in layers,
            constants.LAYER_TEF_N7 in layers
        ])

    @property
    def is_dss_cell(self):
        return self.is_dss and self.is_l700


class RadioDataItemNr5g:
    TYPE = 'site/cell'

    def __init__(self, row_data):
        self.data = row_data
        self.site_databuild = None

    @property
    def site_id(self):
        return self.data.get('gnodebid', None)


class RadioDataItemWcdmaSite:
    TYPE = 'site'

    def __init__(self, row_data):
        self.data = row_data
        self.site_databuild = None

    @property
    def site_id(self):
        return self.data.get('varwbtsid', None)


class RadioDataItemWcdmaCell:
    TYPE = 'cell'

    def __init__(self, row_data):
        self.data = row_data
        self.site_databuild = None

    @property
    def site_id(self):
        return self.data.get('varwbtsid', None)


class RadioDataItemGsm:
    TYPE = 'site/cell'

    def __init__(self, row_data):
        self.data = row_data
        self.site_databuild = None

    @property
    def site_id(self):
        return self.data.get('bcf', None)
