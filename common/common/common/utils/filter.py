import re
from dataclasses import dataclass

from common.database.model import BaseDataModel, BaseTable
from marshmallow import Schema, fields


class FilterSchema(Schema):
    id = fields.Int()
    name = fields.Str()
    value = fields.Str()
    label = fields.Str()
    type = fields.Str()


@dataclass
class FilterModel(BaseDataModel):
    __schema__ = FilterSchema

    id: int
    name: str
    value: str
    label: str
    type: str


class FilterTable(BaseTable):
    __db_table__ = 'filters'
    __db_schema__ = 'toolkit'
    __model__ = FilterModel
    __auto_generated_columns__ = ['id']


class Filter(object):
    def __init__(self, include=[], exclude=[]):
        self.include = include
        self.exclude = exclude

    def filter(self, object):
        if self.excluded(object):
            return False
        elif self.included(object):
            return True
        elif len(self.include) > 0:
            return False
        else:
            return True

    def included(self, object):
        return True if object in self.include else False

    def excluded(self, object):
        return True if object in self.exclude else False


class PatternFilter(Filter):
    def included(self, object):
        for pattern in self.include:
            if re.match(pattern, object):
                return True
        return False

    def excluded(self, object):
        for pattern in self.exclude:
            if re.match(pattern, object):
                return True
        return False


def gsm_import_filter():
    return db_filter('gsm_cmbulk_import')


def wcdma_import_filter():
    return db_filter('wcdma_cmbulk_import')


def lte_import_filter():
    return db_filter('lte_cmbulk_import')


def newradio_import_filter():
    return db_filter('newradio_cmbulk_import')


def full_scf_databuild_filter():
    return db_filter('full_scf_databuild')


def scf_equipment_filter():
    return db_filter('scf_equipment')


def db_filter(name, Filter=PatternFilter):
    table = FilterTable()
    data = table.select(binds={'name': name}, where_fields=['name'])
    include_list = [row.value for row in data if row.type == 1]
    exclude_list = [row.value for row in data if row.type == 0]

    fltr = Filter(include=include_list, exclude=exclude_list)
    return fltr


def create_filter(filterdata):
    kw = {}

    if filterdata['type'] == 'include':
        kw.update({'include': filterdata['value']})
    elif filterdata['type'] == 'exclude':
        kw.update({'exclude': filterdata['value']})

    if filterdata['regex']:
        fltr = PatternFilter(**kw)
    else:
        fltr = Filter(**kw)
    return fltr


def qwerty_filter():
    return Filter(include=['QWERTY'])
