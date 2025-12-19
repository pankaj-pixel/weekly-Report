import common.core.metadata as metadata

NOT_NONE_FIELD = 'CSR'
WCDMA_NOT_NONE_FIELD = 'VarWBTSId'


SITE_REFERENCE_ATTR = 'csr'
BUILD_CODE_ATTR = 'build_code'
TRS_GSM_ID_ATTR = 'bcf_id'
TRS_WCDMA_ID_ATTR = 'wbts_id'
TRS_LTE_ID_ATTR = 'lnbts_id'
TRS_NR5G_ID_ATTR = 'nrbts_id'
RADIO_GSM_ID_ATTR = 'bcf_id'
RADIO_WCDMA_ID_ATTR = 'wbts_id'
RADIO_LTE_ID_ATTR = 'enodebid'
RADIO_NR5G_ID_ATTR = 'nrbts_id'

NODE_REFERENCE_ATTR = {
    'Sheet1': [],
    'Transport': ['mrbts_id', 'wbts_id', 'bcf_id'],
    'Site Specific Information': ['mrbts_id', 'wbts_id', 'bcf_id'],
    'Radio 2G Cell':  [],
    'Radio 2G Nbrs':  [],
    'Radio 3G Node B':  [],
    'Radio 3G Cell':  [],
    'Radio 3G ADJS':  [],
    'Radio 3G ADJI':  [],
    'Radio 4G': ['enodebid'],
    'Radio 5G':  []
}

COMPONENT_REFERENCE_ATTR = {
    'Sheet1': 'unknown',
    'Transport': ['build_code'],
    'Site Specific Information': ['build_code'],
    'Radio 2G Cell':  [],
    'Radio 2G Nbrs':  [],
    'Radio 3G Node B':  [],
    'Radio 3G Cell':  [],
    'Radio 3G ADJS':  [],
    'Radio 3G ADJI':  [],
    'Radio 4G': ['cell_id'],
    'Radio 5G':  []
}


TSSD_SHEET_NAMES = [
    ('Transport', NOT_NONE_FIELD),
    ('Site Specific Information', NOT_NONE_FIELD),
    ('Sheet1', NOT_NONE_FIELD)
]

RSSD_SHEET_NAMES = [
    ('Radio 2G Cell', NOT_NONE_FIELD),
    ('Radio 2G Nbrs', NOT_NONE_FIELD),
    ('Radio 3G Node B', WCDMA_NOT_NONE_FIELD),
    ('Radio 3G Cell', WCDMA_NOT_NONE_FIELD),
    ('Radio 3G ADJS', WCDMA_NOT_NONE_FIELD),
    ('Radio 3G ADJI', WCDMA_NOT_NONE_FIELD),
    ('Radio 4G', NOT_NONE_FIELD),
    ('Radio 5G', NOT_NONE_FIELD)
]

ERI_SHEET_NAMES = [
    ('RBS', NOT_NONE_FIELD),
    ('UtranCells', NOT_NONE_FIELD),
    ('ERBS', NOT_NONE_FIELD),
    ('EUtranCells', NOT_NONE_FIELD),
    ('GRBS', NOT_NONE_FIELD),
    ('NRCELL', NOT_NONE_FIELD)
]


ALLOWED_SHEET_NAMES = [
    *TSSD_SHEET_NAMES,
    *RSSD_SHEET_NAMES,
    *ERI_SHEET_NAMES
]

TEFUK = 1
VFUK = 2

OPERATOR_MAPPING = {
    'TFinTF': TEFUK,
    'VFinVF': VFUK,
    'VFinTF': VFUK,
    'TFinVF': TEFUK,
    None: 0
}

EMS_FIELD = 'OSS'
EMS_NOK1 = 'RC1'
EMS_NOK2 = 'RC2'
EMS_NOK3 = 'RC3'
EMS_NOK4 = 'RC4'

MIMO4X4 = '4x4'
MIMO4X2 = '4x2'
MIMO2X2 = '2x2'
MIMO_DISABLED = ''
MIMO8X8 = '8x8'

MIMO_TYPES = {
    MIMO_DISABLED: '0',
    MIMO2X2: '40',
    MIMO4X2: '41',
    MIMO4X4: '43',
    MIMO8X8: '999'
}

CELL_BANDS = {
    0: 2,
    2: 4,
    4: 16,
    5: 64,
    8: 256,
    6: 128,
    7: 128,
    9: 2048
}

SECTORS = {
    1: 1,
    2: 2,
    3: 4,
    4: 8,
    5: 16,
    6: 32,
    7: 64,
    8: 128,
    9: 256
}

LAYER_TEF_L7 = 'tef_l7'
LAYER_TEF_L8 = 'tef_l8'
LAYER_TEF_L9 = 'tef_l9'
LAYER_TEF_L18 = 'tef_l18'
LAYER_TEF_L21 = 'tef_l21'
LAYER_TEF_L23TD1 = 'tef_l23td1'
LAYER_TEF_L23TD2 = 'tef_l23td2'
LAYER_TEF_L26TD = 'tef_l26td'
LAYER_TEF_IOT = 'tef_iot'
LAYER_TEF_G9 = 'tef_g9'
LAYER_TEF_U9_F3 = 'tef_u9_f3'
LAYER_TEF_U9_F4 = 'tef_u9_f4'
LAYER_TEF_U21_F1 = 'tef_u21_f1'
LAYER_TEF_U21_F2 = 'tef_u21_f2'
LAYER_TEF_N7 = 'tef_n7'
LAYER_TEF_N9 = 'tef_n9'
LAYER_TEF_N21 = 'tef_n21'
LAYER_TEF_N23 = 'tef_n23'
LAYER_TEF_N26 = 'tef_n26'
LAYER_TEF_N34 = 'tef_n34'
LAYER_TEF_N37 = 'tef_n37'

LAYERS_TEF_GSM = [
    LAYER_TEF_G9
]

LAYERS_TEF_WCDMA = [
    LAYER_TEF_U9_F3,
    LAYER_TEF_U9_F4,
    LAYER_TEF_U21_F1,
    LAYER_TEF_U21_F2
]

LAYERS_TEF_LTE = [
    LAYER_TEF_L7,
    LAYER_TEF_L8,
    LAYER_TEF_L9,
    LAYER_TEF_L18,
    LAYER_TEF_L21,
    LAYER_TEF_L23TD1,
    LAYER_TEF_L23TD2,
    LAYER_TEF_L26TD
]

LAYERS_TEF_NR5G = [
    LAYER_TEF_N7,
    LAYER_TEF_N9,
    LAYER_TEF_N21,
    LAYER_TEF_N23,
    LAYER_TEF_N26,
    LAYER_TEF_N34,
    LAYER_TEF_N37
]

LAYERS_TEF = [
    *LAYERS_TEF_GSM,
    *LAYERS_TEF_WCDMA,
    *LAYERS_TEF_LTE,
    *LAYERS_TEF_NR5G
]


LAYER_VF_L8 = 'vf_l8'
LAYER_VF_L9 = 'vf_l9'
LAYER_VF_L18 = 'vf_l18'
LAYER_VF_L21 = 'vf_l21'
LAYER_VF_L26 = 'vf_l26'
LAYER_VF_L14 = 'vf_l14'
LAYER_VF_L26TD = 'vf_l26td'
LAYER_VF_IOT = 'vf_iot'
LAYER_VF_N26 = 'vf_n26'
LAYER_VF_N34 = 'vf_n34'
LAYER_VF_N37 = 'vf_n37'
LAYER_VF_N26TD = 'vf_n26td'
LAYER_VF_G9 = 'vf_g9'
LAYER_VF_U9_F9 = 'vf_u9_f9'
LAYER_VF_U9_F8 = 'vf_u9_f8'
LAYER_VF_U21_F5 = 'vf_u21_f5'
LAYER_VF_U21_F6 = 'vf_u21_f6'

LAYERS_VF_GSM = [
    LAYER_VF_G9
]

LAYERS_VF_WCDMA = [
    LAYER_VF_U9_F9,
    LAYER_VF_U9_F8,
    LAYER_VF_U21_F5,
    LAYER_VF_U21_F6
]

LAYERS_VF_LTE = [
    LAYER_VF_L8,
    LAYER_VF_L9,
    LAYER_VF_L18,
    LAYER_VF_L21,
    LAYER_VF_L26,
    LAYER_VF_L14,
    LAYER_VF_L26TD
]

LAYERS_VF_NR5G = [
    LAYER_VF_N26,
    LAYER_VF_N34,
    LAYER_VF_N37,
    LAYER_VF_N26TD
]

LAYERS_VF = [
    *LAYERS_VF_GSM,
    *LAYERS_VF_WCDMA,
    *LAYERS_VF_LTE,
    *LAYERS_VF_NR5G
]

LAYERS_ALL = [*LAYERS_TEF, *LAYERS_VF]


CARRIER_FIELDS_TEF_LTE = {
    LAYER_TEF_L8: 2,
    LAYER_TEF_L18: 16,
    LAYER_TEF_L21: 64,
    LAYER_TEF_L23TD1: 128,
    LAYER_TEF_L23TD2: 128,
    LAYER_TEF_L9: 4,
    LAYER_TEF_IOT: 0,
    LAYER_TEF_L7: 1,
    LAYER_TEF_L26TD: 256
}

CARRIER_FIELDS_VF_LTE = {
    LAYER_VF_L8: 2,
    LAYER_VF_L18: 16,
    LAYER_VF_L21: 64,
    LAYER_VF_L26: 256,
    LAYER_VF_L14: 2048,
    LAYER_VF_L26TD: 256,
    LAYER_VF_IOT: 0,
    LAYER_VF_L9: 4
}

CARRIER_ID = {
    6400: 1,
    3700: 1,
    3725: 1,
    1226: 1,
    6300: 1,
    1288: 1,
    1228: 1,
    2850: 1,
    199: 1,
    224: 1,
    347: 1,
    323: 1,
    1934: 1,
    39250: 1,
    39448: 2,
}

QCODE_FLEXI_F_CODES = ['6', '7', '8', '9']
QCODE_FLEXI_E_CODES = ['4', '5']
QCODE_AIRSCALE_CODES = ['A', 'B', '1', '2']

PLATFORM_AIRSCALE = 2
PLATFORM_FLEXI = 1

BW10MHZ = 100
BW15MHZ = 150
BW5MHZ = 50
BW20MHZ = 200
BW1MHZ = 14
BW3MHZ = 30

EARFCN_BW = {
    6400: BW10MHZ,
    3700: BW5MHZ,
    3725: BW10MHZ,
    1226: BW5MHZ,
    6300: BW10MHZ,
    1288: BW5MHZ,
    1228: BW5MHZ,
    2850: BW20MHZ,
    199: BW10MHZ,
    224: BW5MHZ,
    347: BW10MHZ,
    323: BW15MHZ,
    1934: BW3MHZ,
    39250: BW20MHZ,
    39448: BW20MHZ
}

LTEMACRO = 'LTE_MACRO'
SMALLCELL = 'LTE_SMALL_CELL'
LTEMICRO = 'LTE_MICRO'

BANDS_EARFCN_TEF_STANDARD = {
    1: 9260,
    2: 6400,
    4: 3725,
    16: 1226,
    64: 199,
    128: 39250
}

BANDS_EARFCN_VF_STANDARD = {
    2: 6300,
    4: 3624,
    16: 1288,
    64: 199,
    128: 347,
    256: 2850
}

BANDS_EARFCN_VF_15MHZ = {
    128: 323
}

EARFCN_L800_TF = 6400
EARFCN_L700_TF = 9260
EARFCN_L900_TF = 3725
EARFCN_L1800_TF = 1226
EARFCN_L2100_TF = 199
EARFCN_L2300C1_TF = 39250
EARFCN_L2300C2_TF = 39448
EARFCN_L1800_SC_TF = 1228

EARFCN_L800_VF = 6300
EARFCN_L900_VF = 3264
EARFCN_L1800_VF = 1288
EARFCN_L2100_VF_10MHZ = 347
EARFCN_L2600_VF = 20850
EARFCN_L2100_VF_15MHZ = 323

EARFCN_L800 = (6400, 6300)
EARFCN_L700 = (9260,)
EARFCN_L900 = (3725, 3264)
EARFCN_L1800 = (1226, 1288)
EARFCN_L2100 = (199, 347, 323)
EARFCN_L2300C1 = (39250,)
EARFCN_L2300C2 = (39448,)
EARFCN_L1800_SC = (1228,)
EARFCN_L2600 = (2850,)

CARRIERS_TEF = {
    (0, metadata.L800): EARFCN_L800_TF,
    (2, metadata.L700): EARFCN_L700_TF,
    (2, metadata.L900): EARFCN_L900_TF,
    (4, metadata.L1800): EARFCN_L1800_TF,
    (5, metadata.L2100): EARFCN_L2100_TF,
    (6, metadata.L2300): EARFCN_L2300C1_TF,
    (7, metadata.L2300): EARFCN_L2300C2_TF,
    (-4, metadata.L1800): EARFCN_L1800_SC_TF
}

CARRIERS_VF = {
    (0, metadata.L800): EARFCN_L800_VF,
    (2, metadata.L900): EARFCN_L900_VF,
    (4, metadata.L1800): EARFCN_L1800_VF,
    (5, metadata.L2100): EARFCN_L2100_VF_10MHZ,
    (-5, metadata.L2100): EARFCN_L2100_VF_15MHZ,
    (8, metadata.L2600): EARFCN_L2100_VF_15MHZ
}


EMS_IP_NOK1 = '10.31.62.28'
EMS_IP_NOK2 = '10.31.63.28'
EMS_IP_NOK3 = '10.31.60.28'
EMS_IP_NOK4 = '10.31.41.28'

DOMAIN_SITE = 1
DOMAIN_CELL = 2
DOMAIN_MANAGEMENT = 4
DOMAIN_HW = 8
