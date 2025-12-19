import logging
from copy import deepcopy

from common.customers.tefuk.internals import search_par_in_templates
from marshmallow import Schema, fields, pre_load

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

HEADERS_V1_7 = [
    'CSR',
    'Build Code',
    'MRBTS ID',
    'WBTS ID',
    'BCF ID',
    '5G TEF outer transport IP address',
    '5G VF outer transport IP address',
    'FDD 5G TEF inner C/U-Plane IP address',
    'TDD 5G TEF inner C/U-Plane IP address',
    'TDD 5G VF inner U-Plane IP address',
    '5G Inner M-Plane IP address',
    '5G TEF SecGW IP address',
    '5G VF SecGW IP address',
    '5G TEF Gateway IP address',
    '5G VF Gateway IP address',
    '4G TEF outer transport IP address',
    '4G TEF outer transport subnet mask',
    '4G VF outer transport IP address',
    '4G VF outer transport subnet mask',
    'FDD 4G TEF inner C/U-Plane IP address',
    'TDD 4G TEF inner C/U-Plane IP address',
    '4G VF inner C/U-Plane IP address',
    '4G Inner M-Plane IP address',
    '4G TEF SecGW IP address',
    '4G VF SecGW IP address',
    '4G TEF Gateway IP address',
    '4G VF Gateway IP address',
    'RNC ID',
    'RNC Iub C/U-Plane IP address',
    'RNC Internal Iub C-Plane subnet address',
    'RNC Internal Iub C-Plane subnet mask',
    'RNC OMU IP address'
]

HEADERS_V1_8 = [
    'CSR',
    'Build Code',
    'MRBTS ID',
    'WBTS ID',
    'BCF ID',
    '5G TEF outer transport IP address',
    '5G VF outer transport IP address',
    'FDD 5G TEF inner C/U-Plane IP address',
    'TDD 5G TEF inner C/U-Plane IP address',
    'TDD 5G VF inner U-Plane IP address',
    '5G Inner M-Plane IP address',
    '5G TEF SecGW IP address',
    '5G VF SecGW IP address',
    '5G TEF Gateway IP address',
    '5G VF Gateway IP address',
    '4G TEF outer transport IP address',
    '4G TEF outer transport subnet mask',
    '4G VF outer transport IP address',
    '4G VF outer transport subnet mask',
    'FDD 4G TEF inner C/U-Plane IP address',
    'TDD 4G TEF inner C/U-Plane IP address',
    '4G VF inner C/U-Plane IP address',
    '4G Inner M-Plane IP address',
    '4G TEF SecGW IP address',
    '4G VF SecGW IP address',
    '4G TEF Gateway IP address',
    '4G VF Gateway IP address',
    'RNC ID',
    'RNC Iub C/U-Plane IP address',
    'RNC Internal Iub C-Plane subnet address',
    'RNC Internal Iub C-Plane subnet mask',
    'RNC OMU IP address',
    '3G C/U-Plane IP address',
    '3G C/U-Plane subnet mask',
    '3G OAM IP address',
    '3G OAM subnet mask',
    '3G Internal OAM subnet IP address',
    '3G C/U-Plane Gateway IP address',
    '3G OAM Gateway IP address',
    'BSC ID',
    'BCSU IP address',
    '2G VLAN IP address',
    '2G VLAN subnet mask',
    '2G VLAN Gateway IP address'
]

HEADERS_V1_9 = [
    'CSR',
    'Build Code',
    'MRBTS ID',
    'WBTS ID',
    'BCF ID',
    '5G TEF outer transport IP address',
    '5G VF outer transport IP address',
    'FDD 5G TEF inner C/U-Plane IP address',
    'TDD 5G TEF inner C/U-Plane IP address',
    'TDD 5G VF inner U-Plane IP address',
    '5G Inner M-Plane IP address',
    '5G TEF SecGW IP address',
    '5G VF SecGW IP address',
    '5G TEF Gateway IP address',
    '5G VF Gateway IP address',
    '4G TEF outer transport IP address',
    '4G TEF outer transport subnet mask',
    '4G VF outer transport IP address',
    '4G VF outer transport subnet mask',
    'FDD 4G TEF inner C/U-Plane IP address',
    'TDD 4G TEF inner C/U-Plane IP address',
    '4G VF inner C/U-Plane IP address',
    '4G Inner M-Plane IP address',
    '4G TEF SecGW IP address',
    '4G VF SecGW IP address',
    '4G TEF Gateway IP address',
    '4G VF Gateway IP address',
    'RNC ID',
    'RNC Iub C/U-Plane IP address',
    'RNC Internal Iub C-Plane subnet address',
    'RNC Internal Iub C-Plane subnet mask',
    'RNC OMU IP address',
    '3G C/U-Plane IP address',
    '3G C/U-Plane subnet mask',
    '3G OAM IP address',
    '3G OAM subnet mask',
    '3G Internal OAM subnet IP address',
    '3G C/U-Plane Gateway IP address',
    '3G OAM Gateway IP address',
    'BSC ID',
    'BCSU IP address',
    '2G VLAN IP address',
    '2G VLAN subnet mask',
    '2G VLAN Gateway IP address',
    'NRBTSID',
    'LNBTSID'
]

HEADERS_V2_0 = [
    'CSR',
    'Build_Code',
    'MRBTS ID',
    'NRBTSID',
    'LNBTSID',
    'WBTS ID',
    'BCF ID',
    'OAM_SecGW_IP_address',
    'OAM_outer_IP_address',
    'OAM_outer_subnet_mask',
    'OAM_inner_IP_address/3G_Internal_OAM_subnet_IP_address',
    'OAM_outer_Gateway_IP_address',
    '5G TEF outer transport IP address',
    '5G VF outer transport IP address',
    'FDD 5G TEF inner C/U-Plane IP address',
    'TDD 5G TEF inner C/U-Plane IP address',
    'TDD 5G VF inner U-Plane IP address',
    '5G Inner M-Plane IP address',
    '5G TEF SecGW IP address',
    '5G VF SecGW IP address',
    '5G TEF Gateway IP address',
    '5G VF Gateway IP address',
    '4G TEF outer transport IP address',
    '4G TEF outer transport subnet mask',
    '4G VF outer transport IP address',
    '4G VF outer transport subnet mask',
    'FDD_4G_TEF_inner_C/U-Plane_IP_address',
    'TDD 4G TEF inner C/U-Plane IP address',
    '4G_VF_inner_C/U-Plane_IP_address',
    '4G Inner M-Plane IP address',
    '4G TEF SecGW IP address',
    '4G VF SecGW IP address',
    '4G TEF Gateway IP address',
    '4G VF Gateway IP address',
    'RNC ID',
    'RNC_Iub_C/U-Plane_IP_address',
    'RNC Internal Iub C-Plane subnet address',
    'RNC Internal Iub C-Plane subnet mask',
    'RNC OMU IP address',
    '3G C/U-Plane IP address',
    '3G C/U-Plane subnet mask',
    '3G C/U-Plane Gateway IP address',
    'BSC ID',
    'BCSU IP address',
    '2G VLAN IP address',
    '2G VLAN subnet mask',
    '2G VLAN Gateway IP address'
]

HEADERS_V2_0b = [
    'CSR',
    'Build_Code',
    'MRBTS_ID',
    'NRBTSID',
    'LNBTSID',
    'WBTS_ID',
    'BCF_ID',
    'OAM_SecGW_IP_address',
    'OAM_outer_IP_address',
    'OAM_outer_subnet_mask',
    'OAM_inner_IP_address/3G_Internal_OAM_subnet_IP_address',
    'OAM_outer_Gateway_IP_address',
    '5G_TEF_outer_transport_IP_address',
    '5G_VF_outer_transport_IP_address',
    'FDD_5G_TEF_inner_C/U-Plane_IP_address',
    'TDD_5G_TEF_inner_C/U-Plane_IP_address',
    'TDD_5G_VF_inner_U-Plane_IP_address',
    '5G_Inner_M-Plane_IP_address',
    '5G_TEF_SecGW_IP_address',
    '5G_VF_SecGW_IP_address',
    '5G_TEF_Gateway_IP_address',
    '5G_VF_Gateway_IP_address',
    '4G_TEF_outer_transport_IP_address',
    '4G_TEF_outer_transport_subnet_mask',
    '4G_VF_outer_transport_IP_address',
    '4G_VF_outer_transport_subnet_mask',
    'FDD_4G_TEF_inner_C/U-Plane_IP_address',
    'TDD_4G_TEF_inner_C/U-Plane_IP_address',
    '4G_VF_inner_C/U-Plane_IP_address',
    '4G_Inner_M-Plane_IP_address',
    '4G_TEF_SecGW_IP_address',
    '4G_VF_SecGW_IP_address',
    '4G_TEF_Gateway_IP_address',
    '4G_VF_Gateway_IP_address',
    'RNC_ID',
    'RNC_Iub_C/U-Plane_IP_address',
    'RNC_Internal_Iub_C-Plane_subnet_address',
    'RNC_Internal_Iub_C-Plane_subnet_mask',
    'RNC_OMU_IP_address',
    '3G_C/U-Plane_IP_address',
    '3G_C/U-Plane_subnet_mask',
    '3G_C/U-Plane_Gateway_IP_address',
    'BSC_ID',
    'BCSU_IP_address',
    '2G_VLAN_IP_address',
    '2G_VLAN_subnet_mask',
    '2G_VLAN_Gateway_IP_address'
]


class SchemaHelper(Schema):
    @property
    def data_keys(self):
        return [field.data_key for _, field in self.fields.items()]

    @property
    def internal_attrs(self):
        return [field for field in self.fields]

    @property
    def fields_dict(self):
        return {
            name: type(field)(data_key=field.data_key)
            for name, field in self.fields.items()
        }

    def data_key_by_attribute(self, attr):
        if attr in self.fields:
            field = self.fields[attr]
            data_key = field.data_key
            return data_key
        return None

    @pre_load
    def preprocess_strings(self, data, **kwargs):
        for key, value in data.items():
            if isinstance(value, str):
                data[key] = value.strip()
        return data


class TSSDv1p8Schema(SchemaHelper):
    csr = fields.Int(data_key='CSR')
    build_code = fields.Str(data_key='Build Code')
    mrbts_id = fields.Int(data_key='MRBTS ID')
    wbts_id = fields.Int(data_key='WBTS ID')
    bcf_id = fields.Int(data_key='BCF ID')
    oam_outer_ip_address = fields.IPv4(data_key='3G OAM IP address')
    oam_outer_subnet_mask = fields.Int(data_key='3G OAM subnet mask')
    oam_inner_ip_address_3g_internal_oam_subnet_ip_address = fields.IPv4(
        data_key='3G Internal OAM subnet IP address')
    oam_outer_gateway_ip_address = fields.IPv4(
        data_key='3G OAM Gateway IP address')
    nr5g_tef_outer_trs_ip_address = fields.IPv4(
        data_key='5G TEF outer transport IP address')
    nr5g_vf_outer_trs_ip_address = fields.IPv4(
        data_key='5G VF outer transport IP address')
    fdd_5g_tef_inner_cuplane_ip_address = fields.IPv4(
        data_key='FDD 5G TEF inner C/U-Plane IP address')
    tdd_5g_tef_inner_cuplane_ip_address = fields.IPv4(
        data_key='TDD 5G TEF inner C/U-Plane IP address')
    tdd_5g_vf_inner_uplane_ip_address = fields.IPv4(
        data_key='TDD 5G VF inner U-Plane IP address')
    nr5g_inner_mplane_ip_address = fields.IPv4(
        data_key='5G Inner M-Plane IP address')
    nr5g_tef_secgw_ip_address = fields.IPv4(
        data_key='5G TEF SecGW IP address')
    nr5g_vf_secgw_ip_address = fields.IPv4(data_key='5G VF SecGW IP address')
    nr5g_tef_gateway_ip_address = fields.IPv4(
        data_key='5G TEF Gateway IP address')
    nr5g_vf_gateway_ip_address = fields.IPv4(
        data_key='5G VF Gateway IP address')
    lte_tef_outer_trs_ip_address = fields.IPv4(
        data_key='4G TEF outer transport IP address')
    lte_tef_outer_trs_subnet_mask = fields.Int(
        data_key='4G TEF outer transport subnet mask')
    lte_vf_outer_trs_ip_address = fields.IPv4(
        data_key='4G VF outer transport IP address')
    lte_vf_outer_trs_subnet_mask = fields.Int(
        data_key='4G VF outer transport subnet mask')
    fdd_4g_tef_inner_cuplane_ip_address = fields.IPv4(
        data_key='FDD 4G TEF inner C/U-Plane IP address')
    tdd_4g_tef_inner_cuplane_ip_address = fields.IPv4(
        data_key='TDD 4G TEF inner C/U-Plane IP address')
    lte_vf_inner_cuplane_ip_address = fields.IPv4(
        data_key='4G VF inner C/U-Plane IP address')
    lte_inner_mplane_ip_address = fields.IPv4(
        data_key='4G Inner M-Plane IP address')
    lte_tef_secgw_ip_address = fields.IPv4(data_key='4G TEF SecGW IP address')
    lte_vf_secgw_ip_address = fields.IPv4(data_key='4G VF SecGW IP address')
    lte_tef_gateway_ip_address = fields.IPv4(
        data_key='4G TEF Gateway IP address')
    lte_vf_gateway_ip_address = fields.IPv4(
        data_key='4G VF Gateway IP address')
    rnc_id = fields.Int(data_key='RNC ID')
    rnc_iub_cuplane_ip_address = fields.IPv4(
        data_key='RNC Iub C/U-Plane IP address')
    rnc_internal_iub_cplane_subnet_address = fields.IPv4(
        data_key='RNC Internal Iub C-Plane subnet address')
    rnc_internal_iub_cplane_subnet_mask = fields.Int(
        data_key='RNC Internal Iub C-Plane subnet mask')
    rnc_omu_ip_address = fields.IPv4(data_key='RNC OMU IP address')
    wcdma_cuplane_ip_address = fields.IPv4(data_key='3G C/U-Plane IP address')
    wcdma_cuplane_subnet_mask = fields.Int(
        data_key='3G C/U-Plane subnet mask')
    wcdma_cuplane_gateway_ip_address = fields.IPv4(
        data_key='3G C/U-Plane Gateway IP address')
    bsc_id = fields.Int(data_key='BSC ID')
    bcsu_ip_address = fields.IPv4(data_key='BCSU IP address')
    gsm_vlan_ip_address = fields.IPv4(data_key='2G VLAN IP address')
    gsm_vlan_subnet_mask = fields.Int(data_key='2G VLAN subnet mask')
    gsm_vlan_ip_gateway = fields.IPv4(data_key='2G VLAN Gateway IP address')

    @property
    def version(self):
        return 'TSSD 1.8'


class TSSDv1p8bSchema(SchemaHelper):
    csr = fields.Int(data_key='CSR')
    build_code = fields.Str(data_key='Build_Code')
    mrbts_id = fields.Int(data_key='MRBTS_ID')
    wbts_id = fields.Int(data_key='WBTS_ID')
    bcf_id = fields.Int(data_key='BCF_ID')
    oam_outer_ip_address = fields.IPv4(data_key='3G_OAM_IP_address')
    oam_outer_subnet_mask = fields.Int(data_key='3G_OAM_subnet_mask')
    oam_inner_ip_address_3g_internal_oam_subnet_ip_address = fields.IPv4(
        data_key='3G_Internal_OAM_subnet_IP_address')
    oam_outer_gateway_ip_address = fields.IPv4(
        data_key='3G_OAM_Gateway_IP_address')
    nr5g_tef_outer_trs_ip_address = fields.IPv4(
        data_key='5G_TEF_outer_transport_IP_address')
    nr5g_vf_outer_trs_ip_address = fields.IPv4(
        data_key='5G_VF_outer_transport_IP_address')
    fdd_5g_tef_inner_cuplane_ip_address = fields.IPv4(
        data_key='FDD_5G_TEF_inner_C/U-Plane_IP_address')
    tdd_5g_tef_inner_cuplane_ip_address = fields.IPv4(
        data_key='TDD_5G_TEF_inner_C/U-Plane_IP_address')
    tdd_5g_vf_inner_uplane_ip_address = fields.IPv4(
        data_key='TDD_5G_VF_inner_U-Plane_IP_address')
    nr5g_inner_mplane_ip_address = fields.IPv4(
        data_key='5G_Inner_M-Plane_IP_address')
    nr5g_tef_secgw_ip_address = fields.IPv4(
        data_key='5G_TEF_SecGW_IP_address')
    nr5g_vf_secgw_ip_address = fields.IPv4(data_key='5G_VF_SecGW_IP_address')
    nr5g_tef_gateway_ip_address = fields.IPv4(
        data_key='5G_TEF_Gateway_IP_address')
    nr5g_vf_gateway_ip_address = fields.IPv4(
        data_key='5G_VF_Gateway_IP_address')
    lte_tef_outer_trs_ip_address = fields.IPv4(
        data_key='4G_TEF_outer_transport_IP_address')
    lte_tef_outer_trs_subnet_mask = fields.Int(
        data_key='4G_TEF_outer_transport_subnet_mask')
    lte_vf_outer_trs_ip_address = fields.IPv4(
        data_key='4G_VF_outer_transport_IP_address')
    lte_vf_outer_trs_subnet_mask = fields.Int(
        data_key='4G_VF_outer_transport_subnet_mask')
    fdd_4g_tef_inner_cuplane_ip_address = fields.IPv4(
        data_key='FDD_4G_TEF_inner_C/U-Plane_IP_address')
    tdd_4g_tef_inner_cuplane_ip_address = fields.IPv4(
        data_key='TDD_4G_TEF_inner_C/U-Plane_IP_address')
    lte_vf_inner_cuplane_ip_address = fields.IPv4(
        data_key='4G_VF_inner_C/U-Plane_IP_address')
    lte_inner_mplane_ip_address = fields.IPv4(
        data_key='4G_Inner_M-Plane_IP_address')
    lte_tef_secgw_ip_address = fields.IPv4(data_key='4G_TEF_SecGW_IP_address')
    lte_vf_secgw_ip_address = fields.IPv4(data_key='4G_VF_SecGW_IP_address')
    lte_tef_gateway_ip_address = fields.IPv4(
        data_key='4G_TEF_Gateway_IP_address')
    lte_vf_gateway_ip_address = fields.IPv4(
        data_key='4G_VF_Gateway_IP_address')
    rnc_id = fields.Int(data_key='RNC_ID')
    rnc_iub_cuplane_ip_address = fields.IPv4(
        data_key='RNC_Iub_C/U-Plane_IP_address')
    rnc_internal_iub_cplane_subnet_address = fields.IPv4(
        data_key='RNC_Internal_Iub_C-Plane_subnet_address')
    rnc_internal_iub_cplane_subnet_mask = fields.Int(
        data_key='RNC_Internal_Iub_C-Plane_subnet_mask')
    rnc_omu_ip_address = fields.IPv4(data_key='RNC_OMU_IP_address')
    wcdma_cuplane_ip_address = fields.IPv4(data_key='3G_C/U-Plane_IP_address')
    wcdma_cuplane_subnet_mask = fields.Int(
        data_key='3G_C/U-Plane_subnet_mask')
    wcdma_cuplane_gateway_ip_address = fields.IPv4(
        data_key='3G_C/U-Plane_Gateway_IP_address')
    bsc_id = fields.Int(data_key='BSC_ID')
    bcsu_ip_address = fields.IPv4(data_key='BCSU_IP_address')
    gsm_vlan_ip_address = fields.IPv4(data_key='2G_VLAN_IP_address')
    gsm_vlan_subnet_mask = fields.Int(data_key='2G_VLAN_subnet_mask')
    gsm_vlan_ip_gateway = fields.IPv4(data_key='2G_VLAN_Gateway_IP_address')

    @property
    def version(self):
        return 'TSSD 1.8b'


class TSSDv1p9Schema(TSSDv1p8Schema):
    nrbts_id = fields.Int(data_key='NRBTSID')
    lnbts_id = fields.Int(data_key='LNBTSID')

    @property
    def version(self):
        return 'TSSD 1.9'


class TSSDv1p9bSchema(TSSDv1p8bSchema):
    nrbts_id = fields.Int(data_key='NRBTSID')
    lnbts_id = fields.Int(data_key='LNBTSID')

    @property
    def version(self):
        return 'TSSD 1.9b'


class TSSDv2p0Schema(TSSDv1p9Schema):
    build_code = fields.Str(data_key='Build_Code')
    oam_secgw_ip_address = fields.IPv4(data_key='OAM_SecGW_IP_address')
    oam_outer_ip_address = fields.IPv4(data_key='OAM_outer_IP_address')
    oam_outer_subnet_mask = fields.Int(data_key='OAM_outer_subnet_mask')
    oam_inner_ip_address_3g_internal_oam_subnet_ip_address = fields.IPv4(
        data_key='OAM_inner_IP_address/3G_Internal_OAM_subnet_IP_address')
    oam_outer_gateway_ip_address = fields.IPv4(
        data_key='OAM_outer_Gateway_IP_address')
    fdd_4g_tef_inner_cuplane_ip_address = fields.IPv4(
        data_key='FDD_4G_TEF_inner_C/U-Plane_IP_address')
    tdd_4g_tef_inner_cuplane_ip_address = fields.IPv4(
        data_key='TDD 4G TEF inner C/U-Plane IP address')
    lte_vf_inner_cuplane_ip_address = fields.IPv4(
        data_key='4G_VF_inner_C/U-Plane_IP_address')
    rnc_iub_cuplane_ip_address = fields.IPv4(
        data_key='RNC_Iub_C/U-Plane_IP_address')

    @property
    def version(self):
        return 'TSSD 2.0'


class TSSDv2p0bSchema(TSSDv1p9bSchema):
    build_code = fields.Str(data_key='Build_Code')
    oam_secgw_ip_address = fields.IPv4(data_key='OAM_SecGW_IP_address')
    oam_outer_ip_address = fields.IPv4(data_key='OAM_outer_IP_address')
    oam_outer_subnet_mask = fields.Int(data_key='OAM_outer_subnet_mask')
    oam_inner_ip_address_3g_internal_oam_subnet_ip_address = fields.IPv4(
        data_key='OAM_inner_IP_address/3G_Internal_OAM_subnet_IP_address')
    oam_outer_gateway_ip_address = fields.IPv4(
        data_key='OAM_outer_Gateway_IP_address')
    fdd_4g_tef_inner_cuplane_ip_address = fields.IPv4(
        data_key='FDD_4G_TEF_inner_C/U-Plane_IP_address')
    tdd_4g_tef_inner_cuplane_ip_address = fields.IPv4(
        data_key='TDD_4G_TEF_inner_C/U-Plane_IP_address')
    lte_vf_inner_cuplane_ip_address = fields.IPv4(
        data_key='4G_VF_inner_C/U-Plane_IP_address')
    rnc_iub_cuplane_ip_address = fields.IPv4(
        data_key='RNC_Iub_C/U-Plane_IP_address')

    @property
    def version(self):
        return 'TSSD 2.0b'


class TSSDv2p0cSchema(TSSDv1p9Schema):
    build_code = fields.Str(data_key='Build_Code')
    oam_secgw_ip_address = fields.IPv4(data_key='OAM SecGW IP address')
    oam_outer_ip_address = fields.IPv4(data_key='OAM outer IP address')
    oam_outer_subnet_mask = fields.Int(data_key='OAM outer subnet mask')
    oam_inner_ip_address_3g_internal_oam_subnet_ip_address = fields.IPv4(
        data_key='OAM inner IP address/3G Internal OAM subnet IP address')
    oam_outer_gateway_ip_address = fields.IPv4(
        data_key='OAM outer Gateway IP address')

    @property
    def version(self):
        return 'TSSD 2.0c'


class TSSDv2p3Schema(TSSDv2p0Schema):

    @property
    def version(self):
        return 'TSSD 2.3'


class TSSDv2p3bSchema(TSSDv2p0bSchema):

    @property
    def version(self):
        return 'TSSD 2.3b'


class TSSDv2p3cSchema(TSSDv2p0cSchema):

    @property
    def version(self):
        return 'TSSD 2.3c'


class TSSDv2p32Schema(TSSDv2p3Schema):
    build_code = fields.Str(data_key='Build Code')
    nrbts_id = fields.Int(data_key='NRBTS ID')
    lnbts_id = fields.Int(data_key='LNBTS ID')

    @property
    def version(self):
        return 'TSSD 2.3-2'


class TSSDv2p3b2Schema(TSSDv2p3bSchema):
    build_code = fields.Str(data_key='Build Code')
    nrbts_id = fields.Int(data_key='NRBTS ID')
    lnbts_id = fields.Int(data_key='LNBTS ID')

    @property
    def version(self):
        return 'TSSD 2.3b-2'


class TSSDv2p3c2Schema(TSSDv2p3cSchema):
    build_code = fields.Str(data_key='Build Code')
    nrbts_id = fields.Int(data_key='NRBTS ID')
    lnbts_id = fields.Int(data_key='LNBTS ID')

    @property
    def version(self):
        return 'TSSD 2.3c-2'


class TSSDOutSchema(SchemaHelper):
    csr = fields.Int(data_key='CSR')
    build_code = fields.Str(data_key='Build Code')
    mrbts_id = fields.Int(data_key='MRBTS ID')
    nrbts_id = fields.Int(data_key='NRBTSID')
    lnbts_id = fields.Int(data_key='LNBTSID')
    wbts_id = fields.Int(data_key='WBTS ID')
    bcf_id = fields.Int(data_key='BCF ID')

    oam_secgw_ip_address = fields.IPv4(data_key='OAM_SecGW_IP_address')
    oam_outer_ip_address = fields.IPv4(data_key='3G OAM IP address')
    oam_outer_subnet_mask = fields.IPv4(data_key='3G OAM subnet mask')
    oam_inner_ip_address_3g_internal_oam_subnet_ip_address = fields.IPv4(
        data_key='3G Internal OAM subnet IP address')
    oam_outer_gateway_ip_address = fields.IPv4(
        data_key='3G OAM Gateway IP address')

    nr5g_tef_outer_trs_ip_address = fields.IPv4(
        data_key='5G TEF outer transport IP address')
    nr5g_vf_outer_trs_ip_address = fields.IPv4(
        data_key='5G VF outer transport IP address')
    fdd_5g_tef_inner_cuplane_ip_address = fields.IPv4(
        data_key='FDD 5G TEF inner C/U-Plane IP address')
    tdd_5g_tef_inner_cuplane_ip_address = fields.IPv4(
        data_key='TDD 5G TEF inner C/U-Plane IP address')
    tdd_5g_vf_inner_uplane_ip_address = fields.IPv4(
        data_key='TDD 5G VF inner U-Plane IP address')
    nr5g_inner_mplane_ip_address = fields.IPv4(
        data_key='5G Inner M-Plane IP address')
    nr5g_tef_secgw_ip_address = fields.IPv4(
        data_key='5G TEF SecGW IP address')
    nr5g_vf_secgw_ip_address = fields.IPv4(data_key='5G VF SecGW IP address')
    nr5g_tef_gateway_ip_address = fields.IPv4(
        data_key='5G TEF Gateway IP address')
    nr5g_vf_gateway_ip_address = fields.IPv4(
        data_key='5G VF Gateway IP address')
    lte_tef_outer_trs_ip_address = fields.IPv4(
        data_key='4G TEF outer transport IP address')
    lte_tef_outer_trs_subnet_mask = fields.Int(
        data_key='4G TEF outer transport subnet mask')
    lte_vf_outer_trs_ip_address = fields.IPv4(
        data_key='4G VF outer transport IP address')
    lte_vf_outer_trs_subnet_mask = fields.Int(
        data_key='4G VF outer transport subnet mask')
    fdd_4g_tef_inner_cuplane_ip_address = fields.IPv4(
        data_key='FDD 4G TEF inner C/U-Plane IP address')
    tdd_4g_tef_inner_cuplane_ip_address = fields.IPv4(
        data_key='TDD 4G TEF inner C/U-Plane IP address')
    lte_vf_inner_cuplane_ip_address = fields.IPv4(
        data_key='4G_VF_inner_C/U-Plane_IP_address')
    lte_inner_mplane_ip_address = fields.IPv4(
        data_key='4G Inner M-Plane IP address')
    lte_tef_secgw_ip_address = fields.IPv4(data_key='4G TEF SecGW IP address')
    lte_vf_secgw_ip_address = fields.IPv4(data_key='4G VF SecGW IP address')
    lte_tef_gateway_ip_address = fields.IPv4(
        data_key='4G TEF Gateway IP address')
    lte_vf_gateway_ip_address = fields.IPv4(
        data_key='4G VF Gateway IP address')
    rnc_id = fields.Int(data_key='RNC ID')
    rnc_iub_cuplane_ip_address = fields.IPv4(
        data_key='RNC_Iub_C/U-Plane_IP_address')
    rnc_internal_iub_cplane_subnet_address = fields.IPv4(
        data_key='RNC Internal Iub C-Plane subnet address')
    rnc_internal_iub_cplane_subnet_mask = fields.IPv4(
        data_key='RNC Internal Iub C-Plane subnet mask')
    rnc_omu_ip_address = fields.IPv4(data_key='RNC OMU IP address')
    wcdma_cuplane_ip_address = fields.IPv4(data_key='3G C/U-Plane IP address')
    wcdma_cuplane_subnet_mask = fields.IPv4(
        data_key='3G C/U-Plane subnet mask')
    wcdma_cuplane_gateway_ip_address = fields.IPv4(
        data_key='3G C/U-Plane Gateway IP address')
    bsc_id = fields.Int(data_key='BSC ID')
    bcsu_ip_address = fields.IPv4(data_key='BCSU IP address')
    gsm_vlan_ip_address = fields.IPv4(data_key='2G VLAN IP address')
    gsm_vlan_subnet_mask = fields.Int(data_key='2G VLAN subnet mask')
    gsm_vlan_ip_gateway = fields.IPv4(data_key='2G VLAN Gateway IP address')
    nr5g_tef_inner_cuplane_ip_address = fields.IPv4(
        data_key='5G TEF inner C/U-Plane IP address')
    wcdma_cuplane_subnet_mask_length = fields.Int(
        data_key='3G C/U-Plane subnet mask length')
    rnc_internal_iub_cplane_subnet_mask_length = fields.Int(
        data_key='RNC Internal Iub C-Plane subnet mask length')
    min_sctp_port = fields.Int(
        data_key='Minimum SCTP port number')
    ftm_ip_address = fields.IPv4(data_key='FTM IP address')
    mp_ip_address = fields.IPv4(data_key='M-Plane IP address')
    bts_ip_address = fields.IPv4(data_key='BTS IP address')


TSSD_INPUT_SCHEMAS = [
    TSSDv1p8Schema,
    TSSDv1p8bSchema,
    TSSDv1p9Schema,
    TSSDv1p9bSchema,
    TSSDv2p0Schema,
    TSSDv2p0bSchema,
    TSSDv2p0cSchema,
    TSSDv2p3Schema,
    TSSDv2p3bSchema,
    TSSDv2p3cSchema,
    TSSDv2p32Schema,
    TSSDv2p3b2Schema,
    TSSDv2p3c2Schema
]


def find_tssd_schema(headers):
    sorted_headers = sorted(headers)
    for schema_class in TSSD_INPUT_SCHEMAS:
        meta = schema_class().data_keys
        sorted_meta = sorted(meta)
        if sorted_headers == sorted_meta:
            return deepcopy(schema_class)

    logger.info(f'Headers={headers}')
    raise Exception('Input sheet cannot be matched to TSSD meta...')


class TrsDatabuildRow:
    TYPE = 'transport'
    IDS = [
        'mrbts_id',
        'lnbts_id',
        'nrbts_id',
        'rnc_id',
        'wbts_id',
        'bsc_id',
        'bcf_id'
    ]

    def __init__(self, row_data):
        self.data = row_data
        self.output_schemas = [TSSDOutSchema]
        self.templates = []

    def find_parameter_in_templates(self, fully_qualified_parameter):
        return search_par_in_templates(self.templates, fully_qualified_parameter)

    def ids(self):
        ids = {item: self.data[item] for item in self.data if item in self.IDS}

        ids = {_id.replace('_i', 'I'): value for _id, value in ids.items()}

        return ids
