import logging
import re
import string
from ipaddress import IPv4Address

from marshmallow import Schema, fields

logger = logging.getLogger()

IPv4 = r'([0-9]{1,3}\.){3}[0-9]{1,3}'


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


def dynamic_schema(meta_dict, name='DynamicSchema'):
    schema_dict = {}
    for key, value in meta_dict.items():
        data_key = key.strip()
        field_value = value

        field_type = schema_field_type(field_value)
        attr_name = safe_attribute_name(data_key).lower()

        kwargs = {'data_key': data_key}
        kwargs = schema_field_meta(field_type, kwargs)

        if attr_name in schema_dict:
            attr_name = f'{attr_name}_'

        schema_dict.update({
            attr_name: field_type(**kwargs)
        })

    schema = Schema.from_dict(schema_dict, name=name)
    schema.version = 'Dynamic 0.0'
    return schema


def schema_field_meta(field_type, kwargs):
    if field_type == fields.IPv4:
        kwargs.update({
            'exploded': True,
            'default': '192.168.1.1'
        })

    if field_type == fields.Str:
        kwargs.update({'default': ''})

    if field_type == fields.Integer or field_type == fields.Integer:
        kwargs.update({'default': -1})

    return kwargs


def schema_field_type(item):
    if isinstance(item, IPv4Address):
        return fields.IPv4

    try:
        int(item)
        return fields.Integer
    except Exception:
        pass

    try:
        float(item)
        return fields.Float
    except Exception:
        pass

    try:
        item = str(item).strip()
        if re.match(IPv4, item):
            return fields.IPv4
        return fields.Str
    except Exception:
        pass

    '''if isinstance(item, int):
        return fields.Integer

    if isinstance(item, float):
        return fields.Float

    if isinstance(item, str):
        item = item.strip()
        if re.match(IPv4, item):
            return fields.IPv4
        return fields.Str'''

    return fields.Str


def build_schema(databuild_row, name='TrsSchema'):
    for field, value in databuild_row.items():
        if value is None:
            databuild_row[field] = ''
    meta_dict = databuild_row
    schema_class = dynamic_schema(meta_dict, name)
    return schema_class
