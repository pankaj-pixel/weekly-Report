from dataclasses import dataclass

from common.database.model import BaseDataModel, BaseTable
from marshmallow import Schema, fields


class ToolkitParameterSchema(Schema):
    name = fields.Str()
    value = fields.Str()
    label = fields.Str()


@dataclass
class ToolkitParameterModel(BaseDataModel):
    __schema__ = ToolkitParameterSchema

    name: str
    value: str
    label: str


class ToolkitParameterTable(BaseTable):
    __db_table__ = 'parameter'
    __db_schema__ = 'toolkit'
    __model__ = ToolkitParameterModel
