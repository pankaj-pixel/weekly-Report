import logging
from dataclasses import dataclass

from common.database.model import BaseDataModel, BaseTable
from marshmallow import Schema, fields

'''
################################################################################
nokia.parameter_enumeration table
################################################################################
'''


class ParameterEnumerationSchema(Schema):
    ID = fields.Str()
    Abbreviated_name = fields.Str()
    Parameter_name = fields.Str()
    Adaptation = fields.Str()
    Release = fields.Str()
    Managed_object = fields.Str()
    Modification = fields.Str()
    Description = fields.Str()
    Range_and_step = fields.Str()
    Formula_for_getting_internal_value = fields.Str()
    Default_value = fields.Str()
    RAC_DB_table_name = fields.Str()
    RAC_DB_column_name = fields.Str()
    Data_type = fields.Str()
    internal = fields.Str()
    ui = fields.Str()


@dataclass
class ParameterEnumerationModel(BaseDataModel):
    __schema__ = ParameterEnumerationSchema

    ID: str
    Abbreviated_name: str
    Parameter_name: str
    Adaptation: str
    Release: str
    Managed_object: str
    Modification: str
    Description: str
    Range_and_step: str
    Formula_for_getting_internal_value: str
    Default_value: str
    RAC_DB_table_name: str
    RAC_DB_column_name: str
    Data_type: str
    internal: str
    ui: str


class ParameterEnumerationView(BaseTable):
    __db_table__ = 'parameter_enumeration'
    __db_schema__ = 'nokia'
    __model__ = ParameterEnumerationModel


'''
################################################################################
nokia.nok_parameter_definitions table
################################################################################
'''


class ParameterDefinitionsSchema(Schema):
    ID = fields.Str()
    Abbreviated_name = fields.Str()
    Parameter_name = fields.Str()
    Adaptation = fields.Str()
    Release = fields.Str()
    Managed_object = fields.Str()
    Modification = fields.Str()
    Description = fields.Str()
    Range_and_step = fields.Str()
    Formula_for_getting_internal_value = fields.Str()
    Default_value = fields.Str()
    RAC_DB_table_name = fields.Str()
    RAC_DB_column_name = fields.Str()
    Data_type = fields.Str()


@dataclass
class ParameterDefinitionsModel(BaseDataModel):
    __schema__ = ParameterDefinitionsSchema

    ID: str
    Abbreviated_name: str
    Parameter_name: str
    Adaptation: str
    Release: str
    Managed_object: str
    Modification: str
    Description: str
    Range_and_step: str
    Formula_for_getting_internal_value: str
    Default_value: str
    RAC_DB_table_name: str
    RAC_DB_column_name: str
    Data_type: str


class ParameterDefinitionsTable(BaseTable):
    __db_table__ = 'nok_parameter_definitions'
    __db_schema__ = 'nokia'
    __model__ = ParameterDefinitionsModel
