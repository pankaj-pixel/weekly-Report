from dataclasses import dataclass

from common.database.model import BaseDataModel, BaseTable
from marshmallow import Schema, fields
from psycopg2.sql import SQL, Identifier, Literal, Placeholder

'''
################################################################################
reporting.report_definitions table
################################################################################
'''


class ReportDefinitionsSchema(Schema):
    id = fields.Int()
    vendor = fields.Int()
    name = fields.Str()
    label = fields.Str()
    short_label = fields.Str(data_key='shortLabel')
    description = fields.Str()
    sql = fields.Str()
    visible = fields.Bool()


@dataclass
class ReportDefinitionsModel(BaseDataModel):
    __schema__ = ReportDefinitionsSchema

    id: int
    vendor: int
    name: str
    label: str
    short_label: str
    description: str
    sql: str
    visible: bool


class ReportDefinitionsTable(BaseTable):
    __db_table__ = 'report_definitions'
    __db_schema__ = 'reporting'
    __model__ = ReportDefinitionsModel
    __auto_generated_columns__ = ['id']


'''
################################################################################
reporting.report_definitions virtual view
################################################################################
'''


class ReportDefinitionViewSchema(Schema):
    id = fields.Int()
    vendor = fields.Int()
    name = fields.Str()
    label = fields.Str()
    short_label = fields.Str(data_key='shortLabel')
    description = fields.Str()
    vendor_name = fields.Str(data_key='vendorName')
    visible = fields.Bool()


@dataclass
class ReportDefinitionViewModel(BaseDataModel):
    __schema__ = ReportDefinitionViewSchema

    id: int
    vendor: int
    name: str
    label: str
    short_label: str
    description: str
    vendor_name: str
    visible: bool


class ReportDefinitionView(BaseTable):
    __db_table__ = ''
    __db_schema__ = ''
    __model__ = ReportDefinitionViewModel

    def _select_sql(self, where_fields, limit, order_by, order):
        return SQL('''SELECT
    b.name as vendor_name,
    a.id,
    a.vendor,
    a.name,
    a.label,
    a.description,
    a.short_label,
    a.visible
FROM
    reporting.report_definitions a
    join toolkit.vendors b on b.bit_value = a.vendor''')
