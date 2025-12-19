import ipaddress
import logging
import re

import common.utils.iptools as iptools
from common.customers.tefuk.ciq.schemautils import (schema_field_meta,
                                                    schema_field_type)
from common.customers.tefuk.ciq.tssd import SchemaHelper
from marshmallow import Schema

logger = logging.getLogger()


def netmask(input):
    import common.utils.iptools as iptools

    try:
        as_int = int(input)
        mask = iptools.mask_from_bits('192.168.1.0', as_int)
        return ipaddress.IPv4Address(mask)
    except Exception:
        try:
            as_string = input.strip().strip('/')
            as_int = int(as_string)
            mask = iptools.mask_from_bits('192.168.1.0', as_int)
            return ipaddress.IPv4Address(mask)
        except Exception:
            return input


def strip_and_replace_whitespace(text):
    return text.strip().replace(' ', '_')


def make_boolean(input):
    trues = ['enable', 'enabled', 'on', 'active', 1, 'true', 'selected', '1']

    falses = ['disable', 'disabled', 'off', 'inactive', 0, 'false', 'not',
              'not selected', '0', 'not applicable']

    test_value = str(input).lower().strip()

    if test_value in trues:
        return 'true'

    if test_value in falses:
        return 'false'

    return 'false'


def netmask_length(value):
    netmask_length = value.strip().strip('/')
    return int(netmask_length)


def bcf_bts_id_value(value):
    match = re.match(r'.*(?:BTS|BCF)\s*\=\s*(\d+).*', value)
    if match:
        return int(match.group(1))
    else:
        try:
            return int(value)
        except Exception:
            return value


def netmask_int(netmask):
    import common.utils.iptools as iptools
    return iptools.bits_from_mask(netmask)


def port_speed(text):
    text = text.upper()
    options = (
        ('AUTODETECT', 'AUTODETECT'),
        ('100M', '100MBIT_FULL'),
        ('1000M', '1000MBIT_FULL'),
        ('1000', 1000),
        ('100', 100)
    )
    for option in options:
        if option[0] in text:
            return option[1]
    return text


def gsm_clock_mode(text):
    text = text.upper()
    if 'NOT APPLICABLE' in text:
        return 'Automatic'
    options = {
        'AUTOMATIC': 'Automatic',
        'MANUAL MASTER': 'Manual Master',
        'MANUAL SLAVE': 'Manual Slave',
        'MANUAL SINGLE PORT': 'Manual Single Port',
        'MANUAL MULTIPORT': 'Manual Multiport'
    }
    for option in options:
        if option in text:
            return options[option]


def gsm_auto_negotiation(text):
    text = text.upper()
    if 'NOT SELECTED' in text:
        return 'false'
    if 'SELECTED' in text:
        return 'true'
    return 'false'


def path_type(input):
    type = input.strip().lower()
    types = {
        'off': 'TPS_OFF',
        'wfq': 'TPS_WFQ',
        'path': 'TPS_PATH'
    }
    return types.get(type, 'TPS_OFF')


def make_ipv4(input):
    regexp = r'([0-9]{1,3}\.){3}[0-9]{1,3}'
    if re.match(regexp, input):
        ip_string = input.strip()
        return ipaddress.IPv4Address(ip_string)

    return input


def sctp_port(data):
    bts_id = data['wbts_id']
    return 50000 + ((bts_id * 10) + 1)


def next_ip_address(ip):
    next_ip = iptools.next_address(ip)
    return ipaddress.IPv4Address(next_ip)


def ip_address_add_2(ip):
    nth_ip = iptools.next_nth_address(ip, 2)
    return ipaddress.IPv4Address(nth_ip)


def default_gateway(data):
    gw = data['wcdma_cuplane_gateway_ip_address']
    return gw


def oam_gateway(data):
    gw = data.get(
        'wcdma_cuplane_gateway_ip_address', ipaddress.IPv4Address('10.0.0.0'))
    return gw


def sir_total(template_data):
    return template_data['sirTotal']


def cac_committed_bit_rate(template_data):
    return template_data['cacCommittedBitRate']


def nr_tef_inner_cu_plane_ip(data):
    build_code = data.get('build_code', '__')
    second_char = build_code[1]

    if second_char == 'A':
        ip = data.get('tdd_5g_tef_inner_cuplane_ip_address', None)
    elif second_char == 'B':
        ip = data.get('fdd_5g_tef_inner_cuplane_ip_address', None)
    else:
        ip = None

    return ipaddress.IPv4Address(ip)


class DatabuildRule:
    TARGET_ID = 'default'
    DONOR_ID = None

    def __init__(self, row, schema_class):
        self.row = {**row}
        self.schema_class = schema_class
        self.current_value = self.row.get(
            self.TARGET_ID, self.row.get(self.DONOR_ID, None))
        self.result = None
        self.new_value = self._apply()
        self._update()

    def _apply(self):
        return None

    def _update(self):
        if self.new_value is not None:
            logger.debug(
                f'Applying rule for {self.TARGET_ID}({self.DONOR_ID}) ==> {self.new_value}')
            self.result = {self.TARGET_ID: self.new_value}


class WCDMAMinSctpPort(DatabuildRule):
    TARGET_ID = 'min_sctp_port'
    DONOR_ID = 'wbts_id'

    def _apply(self):
        if self.DONOR_ID in self.row:
            wbts_id = self.row.get('wbts_id', -1)
            value = 50000 + ((wbts_id * 10) + 1)
            return value

        return None


class WCDMAMpIpAddress(DatabuildRule):
    TARGET_ID = 'mp_ip_address'
    DONOR_ID = 'oam_inner_ip_address_3g_internal_oam_subnet_ip_address'

    def _apply(self):
        if self.DONOR_ID in self.row:
            ip = self.row[self.DONOR_ID]
            return next_ip_address(ip)

        return None


class WCDMAFtmIpAddress(DatabuildRule):
    TARGET_ID = 'ftm_ip_address'
    DONOR_ID = 'oam_inner_ip_address_3g_internal_oam_subnet_ip_address'

    def _apply(self):
        if self.DONOR_ID in self.row:
            ip = self.row[self.DONOR_ID]
            return next_ip_address(ip)

        return None


class WCDMABtsIpAddress(DatabuildRule):
    TARGET_ID = 'bts_ip_address'
    DONOR_ID = 'oam_inner_ip_address_3g_internal_oam_subnet_ip_address'

    def _apply(self):
        if self.DONOR_ID in self.row:
            ip = self.row[self.DONOR_ID]
            return ip_address_add_2(ip)

        return None


class WCDMADefaultGateway(DatabuildRule):
    TARGET_ID = 'default_gateway'
    DONOR_ID = 'wcdma_cuplane_gateway_ip_address'

    def _apply(self):
        if self.DONOR_ID in self.row:
            return self.row[self.DONOR_ID]

        return None


class WCDMAOamGateway(DatabuildRule):
    TARGET_ID = 'oam_gateway'
    DONOR_ID = 'wcdma_cuplane_gateway_ip_address'

    def _apply(self):
        if self.DONOR_ID in self.row:
            return self.row[self.DONOR_ID]

        return None


class WCDMACuplaneSubnetMask(DatabuildRule):
    TARGET_ID = 'wcdma_cuplane_subnet_mask'

    def _apply(self):
        if self.TARGET_ID in self.row:
            self.current_value = self.row[self.TARGET_ID]
            return netmask(self.row[self.TARGET_ID])

        return None


class WCDMACuplaneSubnetMaskLength(DatabuildRule):
    TARGET_ID = 'wcdma_cuplane_subnet_mask_length'
    DONOR_ID = 'wcdma_cuplane_subnet_mask'

    def _apply(self):
        if self.DONOR_ID in self.row:
            self.current_value = self.row[self.DONOR_ID]
            return self.current_value

        return None


class WCDMARncInternalCuplaneSubnetMask(DatabuildRule):
    TARGET_ID = 'rnc_internal_iub_cplane_subnet_mask'

    def _apply(self):
        if self.TARGET_ID in self.row:
            self.current_value = self.row[self.TARGET_ID]
            return netmask(self.row[self.TARGET_ID])

        return None


class WCDMARncInternalCuplaneSubnetMaskLength(DatabuildRule):
    TARGET_ID = 'rnc_internal_iub_cplane_subnet_mask_length'
    DONOR_ID = 'rnc_internal_iub_cplane_subnet_mask'

    def _apply(self):
        if self.DONOR_ID in self.row:
            self.current_value = self.row[self.DONOR_ID]
            return self.current_value

        return None


class WCDMAOamOuterSubnetMask(DatabuildRule):
    TARGET_ID = 'oam_outer_subnet_mask'

    def _apply(self):
        if self.TARGET_ID in self.row:
            self.current_value = self.row[self.TARGET_ID]
            return netmask(self.row[self.TARGET_ID])

        return None


class NR5GTefInnerCuplaneIpAddressTdd(DatabuildRule):
    TARGET_ID = 'nr5g_tef_inner_cuplane_ip_address'
    DONOR_ID = 'tdd_5g_tef_inner_cuplane_ip_address'

    def _apply(self):
        if self.DONOR_ID in self.row:
            build_code = self.row.get('build_code', '__')
            second_char = build_code[1]

            if second_char == 'A':
                ip = self.row.get('tdd_5g_tef_inner_cuplane_ip_address', None)
                return ipaddress.IPv4Address(ip)

        return None


class NR5GTefInnerCuplaneIpAddressFdd(DatabuildRule):
    TARGET_ID = 'nr5g_tef_inner_cuplane_ip_address'
    DONOR_ID = 'fdd_5g_tef_inner_cuplane_ip_address'

    def _apply(self):
        if self.DONOR_ID in self.row:
            build_code = self.row.get('build_code', '__')
            second_char = build_code[1]

            if second_char == 'B':
                ip = self.row.get('fdd_5g_tef_inner_cuplane_ip_address', None)
                return ipaddress.IPv4Address(ip)

        return None


class WCDMACsrForSite(DatabuildRule):
    TARGET_ID = 'csr'
    DONOR_ID = 'varwbtsname'

    def _apply(self):
        if self.DONOR_ID in self.row:
            csr = re.match(r'W(\d{6})_', self.row[self.DONOR_ID])
            if csr:
                return int(csr.group(1))

        return None


class WCDMACsrForCell(DatabuildRule):
    TARGET_ID = 'csr'
    DONOR_ID = 'varcellname'

    def _apply(self):
        if self.DONOR_ID in self.row:
            csr = re.match(r'(\d{6})_', self.row[self.DONOR_ID])
            if csr:
                return int(csr.group(1))

        return None


_DATABUILD_RULES = [
    WCDMAMinSctpPort,
    WCDMAMpIpAddress,
    WCDMAFtmIpAddress,
    WCDMABtsIpAddress,
    WCDMADefaultGateway,
    WCDMAOamGateway,
    WCDMACuplaneSubnetMask,
    WCDMACuplaneSubnetMaskLength,
    WCDMARncInternalCuplaneSubnetMask,
    WCDMARncInternalCuplaneSubnetMaskLength,
    WCDMAOamOuterSubnetMask,
    NR5GTefInnerCuplaneIpAddressTdd,
    NR5GTefInnerCuplaneIpAddressFdd,
    WCDMACsrForSite,
    WCDMACsrForCell
]

DATABUILD_RULES = [
    rule for rule in _DATABUILD_RULES
]
