import logging
import re
import string

import common.utils.iptools as iptools

ip = '([0-9]{1,3}\\.){3}[0-9]{1,3}'
pattern_3GPP36413 = r'^[A-Za-z0-9_\'\=\(\)\+\,-\.\/\:\?\s\$\{\}]+$'
allowed_3GPP36413 = list(string.ascii_letters)
allowed_3GPP36413.extend(list(string.digits))
allowed_3GPP36413.extend([
    '_',
    '\'',
    '=',
    '(',
    ')',
    '+',
    ',',
    '-',
    '.',
    '/',
    ':',
    '?',
    ' ',
    '$',
    '{',
    '}'
])


def validate(value):
    value = str(value)
    if ip_string(value):
        return ip_string(value)

    if allowed(value):
        return value
        # return typed(value)
    else:
        return remove_prohibited(value)


def ip_string(value):
    match = re.search(ip, value)
    if match:
        return iptools.ip_address(value)
    return None


def allowed(value):
    match = re.search(pattern_3GPP36413, value)
    if match:
        return value
    return None


def remove_prohibited(value):
    if value == '':
        return ''
    newvalue = []
    for char in value:
        if char in allowed_3GPP36413:
            newvalue.append(char)
    logging.warning(
        'Invalid characters!! Updating "{}" as "{}".'.format(
            value,
            ''.join(newvalue)
        )
    )
    return ''.join(newvalue)


def clean_value(value):
    if type(value) is str:
        return value.strip()
    else:
        return value


def mbps(value):
    match = re.match('\\s*([0-9\\.]+)\\s*([MmKkBbPpSs]+)', value)
    if match:
        if re.match('[Mm]+[BbPpSs]+', match.group(2)):  # is Mega per second
            mbps = float(match.group(1))
            return mbps
        elif re.match('[Kk]+[BbPpSs]+', match.group(2)):  # is Kilo per second
            mbps = float(match.group(1)) / 1000
            return mbps
        elif re.match('[BbPpSs]+', match.group(2)):  # is per second
            mbps = float(match.group(1)) / 1000000
            return mbps
        else:
            logging.debug('Non match...')
    else:
        logging.debug(value)
    return 0


def safe_attribute_name(value, replacement='_'):
    newvalue = []
    allowed = list(string.ascii_letters)
    allowed.extend(list(string.digits))
    allowed.append('_')
    for index, char in enumerate(value):
        if index == 0 and char in list(string.digits):
            newvalue.append('x')
        if char in allowed:
            newvalue.append(char)
        else:
            newvalue.append(replacement)
    return ''.join(newvalue)


def typed(obj):
    if isinstance(obj, str):
        if '.' in str(obj):
            try:
                result = float(obj)
                return result
            except:
                pass

        try:
            result = int(obj)
            return result
        except:
            pass

    return obj
