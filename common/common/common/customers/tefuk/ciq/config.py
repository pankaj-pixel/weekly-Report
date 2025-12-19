from common.customers.tefuk.ciq.ciq import CIQRow
from common.customers.tefuk.ciq.rssd import (RadioDataItemGsm,
                                             RadioDataItemLte,
                                             RadioDataItemNr5g,
                                             RadioDataItemWcdmaCell,
                                             RadioDataItemWcdmaSite)
from common.customers.tefuk.ciq.tssd import TrsDatabuildRow

GSM = 4
WCDMA = 2
LTE = 1
NR5G = 8

SHEET_CONFIG = {
    'Sheet1': {
        'site_id_attr': 'csr',
        'node_id_attrs': [],
        'component_id_attrs': [],
        'domain': '',
        'model': CIQRow,
        'not_none': 'CSR'
    },
    'Transport': {
        'site_id_attr': 'csr',
        'node_id_attrs': ['wbts_id', 'bcf_id', 'mrbts_id'],
        'component_id_attrs':  ['build_code'],
        'domain': GSM + WCDMA + LTE + NR5G,
        'model': TrsDatabuildRow,
        'not_none': 'CSR'
    },
    'Site Specific Information': {
        'site_id_attr': 'csr',
        'node_id_attrs': ['wbts_id', 'bcf_id', 'mrbts_id'],
        'component_id_attrs':  ['build_code'],
        'domain': GSM + WCDMA + LTE + NR5G,
        'model': TrsDatabuildRow,
        'not_none': 'CSR'
    },
    'Radio 2G Cell': {
        'site_id_attr': 'csr',
        'node_id_attrs': ['bcf'],
        'component_id_attrs': ['bts_id'],
        'domain': GSM,
        'model': RadioDataItemGsm,
        'not_none': 'CSR'
    },
    'xRadio 2G Nbrs': {
        'site_id_attr': 'csr',
        'node_id_attrs': ['bcf'],
        'component_id_attrs': ['bts_id'],
        'domain': GSM,
        'model': CIQRow,
        'not_none': 'CSR'
    },
    'Radio 3G Node B': {
        'site_id_attr': 'csr',
        'node_id_attrs': ['varwbtsid'],
        'component_id_attrs': ['varwbtsid'],
        'domain': WCDMA,
        'model': RadioDataItemWcdmaSite,
        'not_none': 'VarWBTSId'
    },
    'Radio 3G Cell': {
        'site_id_attr': 'csr',
        'node_id_attrs': ['varwbtsid'],
        'component_id_attrs': ['varlcrid'],
        'domain': WCDMA,
        'model': RadioDataItemWcdmaCell,
        'not_none': 'VarWBTSId'
    },
    'xRadio 3G ADJS': {
        'site_id_attr': 'csr',
        'node_id_attrs': [],
        'component_id_attrs': [],
        'domain': WCDMA,
        'model': CIQRow,
        'not_none': 'VarWBTSId'
    },
    'xRadio 3G ADJI': {
        'site_id_attr': 'csr',
        'node_id_attrs': [],
        'component_id_attrs': [],
        'domain': WCDMA,
        'model': CIQRow
    },
    'Radio 4G': {
        'site_id_attr': 'csr',
        'node_id_attrs': ['enodebid'],
        'component_id_attrs': ['cell_id'],
        'domain': LTE,
        'model': RadioDataItemLte,
        'not_none': 'CSR'
    },
    'Radio 5G': {
        'site_id_attr': 'csr',
        'node_id_attrs': ['gnodebid'],
        'component_id_attrs': ['cell_id'],
        'domain': NR5G,
        'model': RadioDataItemNr5g,
        'not_none': 'CSR'
    }
}
