import logging
from dataclasses import dataclass

from common.database import db, peewee_db
from common.database.model import BaseDataModel, BaseTable
from common.database.models.tefuk import NokiaSite, TransmissionTemplate
from marshmallow import Schema, fields
from peewee import (CompositeKey, ForeignKeyField, IntegerField, Model,
                    TextField, fn)
from psycopg2.sql import SQL, Identifier, Literal, Placeholder

logger = logging.getLogger()

DB_SCHEMA = 'toolkit'


class ORMModel(Model):
    class Meta:
        database = peewee_db
        schema = DB_SCHEMA


'''
################################################################################
toolkit.users table
################################################################################
'''


class UserSchema(Schema):
    username = fields.Str()
    email = fields.Str()
    role = fields.Int()


user_schema = UserSchema()
users_schema = UserSchema(many=True)


class User(ORMModel):
    username = TextField(primary_key=True)
    email = TextField()
    role = IntegerField()

    class Meta:
        table_name = 'users'


'''
################################################################################
toolkit.roles table
################################################################################
'''


class RoleSchema(Schema):
    id = fields.Int()
    role = fields.Str()
    description = fields.Str()


role_schema = RoleSchema()
roles_schema = RoleSchema(many=True)


class Role(ORMModel):
    id = IntegerField(primary_key=True)
    role = TextField()
    description = TextField()

    class Meta:
        table_name = 'roles'


'''
################################################################################
user role
################################################################################
'''


class UserRoleSchema(Schema):
    username = fields.Str()
    email = fields.Str()
    role = fields.Str()
    description = fields.Str()


user_role_schema = UserRoleSchema()
users_roles_schema = UserRoleSchema(many=True)


def user_role(email):
    users = User.select(
        User.username,
        User.email,
        Role.role,
        Role.description
    ).join(
        Role,
        on=(User.role == Role.id)
    ).where(User.email == email).objects()
    return users


'''
################################################################################
information_schema.columns table
################################################################################
'''


class InfoSchemaColumnsSchema(Schema):

    table_catalog = fields.Str(allow_none=True)
    table_schema = fields.Str(allow_none=True)
    table_name = fields.Str(allow_none=True)
    column_name = fields.Str(allow_none=True)
    ordinal_position = fields.Int(allow_none=True)
    column_default = fields.Str(allow_none=True)
    is_nullable = fields.Str(allow_none=True)
    data_type = fields.Str(allow_none=True)
    character_maximum_length = fields.Int(allow_none=True)
    character_octet_length = fields.Int(allow_none=True)
    numeric_precision = fields.Int(allow_none=True)
    numeric_precision_radix = fields.Int(allow_none=True)
    numeric_scale = fields.Int(allow_none=True)
    datetime_precision = fields.Int(allow_none=True)
    interval_type = fields.Str(allow_none=True)
    interval_precision = fields.Int(allow_none=True)
    character_set_catalog = fields.Str(allow_none=True)
    character_set_schema = fields.Str(allow_none=True)
    character_set_name = fields.Str(allow_none=True)
    collation_catalog = fields.Str(allow_none=True)
    collation_schema = fields.Str(allow_none=True)
    collation_name = fields.Str(allow_none=True)
    domain_catalog = fields.Str(allow_none=True)
    domain_schema = fields.Str(allow_none=True)
    domain_name = fields.Str(allow_none=True)
    udt_catalog = fields.Str(allow_none=True)
    udt_schema = fields.Str(allow_none=True)
    udt_name = fields.Str(allow_none=True)
    scope_catalog = fields.Str(allow_none=True)
    scope_schema = fields.Str(allow_none=True)
    scope_name = fields.Str(allow_none=True)
    maximum_cardinality = fields.Int(allow_none=True)
    dtd_identifier = fields.Str(allow_none=True)
    is_self_referencing = fields.Str(allow_none=True)
    is_identity = fields.Str(allow_none=True)
    identity_generation = fields.Str(allow_none=True)
    identity_start = fields.Str(allow_none=True)
    identity_increment = fields.Str(allow_none=True)
    identity_maximum = fields.Str(allow_none=True)
    identity_minimum = fields.Str(allow_none=True)
    identity_cycle = fields.Str(allow_none=True)
    is_generated = fields.Str(allow_none=True)
    generation_expression = fields.Str(allow_none=True)
    is_updatable = fields.Str(allow_none=True)


class Columns(ORMModel):
    table_catalog = TextField()
    table_schema = TextField()
    table_name = TextField()
    column_name = TextField()
    ordinal_position = IntegerField()
    column_default = TextField()
    is_nullable = TextField()
    data_type = TextField()
    character_maximum_length = IntegerField()
    character_octet_length = IntegerField()
    numeric_precision = IntegerField()
    numeric_precision_radix = IntegerField()
    numeric_scale = IntegerField()
    datetime_precision = IntegerField()
    interval_type = TextField()
    interval_precision = IntegerField()
    character_set_catalog = TextField()
    character_set_schema = TextField()
    character_set_name = TextField()
    collation_catalog = TextField()
    collation_schema = TextField()
    collation_name = TextField()
    domain_catalog = TextField()
    domain_schema = TextField()
    domain_name = TextField()
    udt_catalog = TextField()
    udt_schema = TextField()
    udt_name = TextField()
    scope_catalog = TextField()
    scope_schema = TextField()
    scope_name = TextField()
    maximum_cardinality = IntegerField()
    dtd_identifier = TextField()
    is_self_referencing = TextField()
    is_identity = TextField()
    identity_generation = TextField()
    identity_start = TextField()
    identity_increment = TextField()
    identity_maximum = TextField()
    identity_minimum = TextField()
    identity_cycle = TextField()
    is_generated = TextField()
    generation_expression = TextField()
    is_updatable = TextField()

    class Meta:
        schema = 'information_schema'
        table_name = 'columns'
        primary_key = False


'''
################################################################################
information_schema.tables table
################################################################################
'''


class InfoSchemaTablesSchema(Schema):

    table_catalog = fields.Str(allow_none=True)
    table_schema = fields.Str(allow_none=True)
    table_name = fields.Str(allow_none=True)
    table_type = fields.Str(allow_none=True)
    self_referencing_column_name = fields.Str(allow_none=True)
    reference_generation = fields.Str(allow_none=True)
    user_defined_type_catalog = fields.Str(allow_none=True)
    user_defined_type_schema = fields.Str(allow_none=True)
    user_defined_type_name = fields.Str(allow_none=True)
    is_insertable_into = fields.Str(allow_none=True)
    is_typed = fields.Str(allow_none=True)
    commit_action = fields.Str(allow_none=True)


class Tables(ORMModel):
    table_catalog = TextField()
    table_schema = TextField()
    table_name = TextField()
    table_type = TextField()
    self_referencing_column_name = TextField()
    reference_generation = TextField()
    user_defined_type_catalog = TextField()
    user_defined_type_schema = TextField()
    user_defined_type_name = TextField()
    is_insertable_into = TextField()
    is_typed = TextField()
    commit_action = TextField()

    class Meta:
        schema = 'information_schema'
        table_name = 'tables'
        primary_key = False


'''
################################################################################
system.technology table
################################################################################
'''


class Technology(ORMModel):
    bit_index = IntegerField()
    bit_value = IntegerField()
    technology = IntegerField()
    label = TextField()

    class Meta:
        table_name = 'technologies'
        primary_key = CompositeKey('bit_index', 'bit_value', 'technology')


'''
################################################################################
trs dashboard
################################################################################
'''


class TrsDashboardSchema(Schema):

    technology = fields.Str()
    trs_release = fields.Str(data_key='trsRelease')
    count = fields.Int()


trs_dashboard_schema = TrsDashboardSchema()
trs_dashboards_schema = TrsDashboardSchema(many=True)


def trs_sw_summary():
    rows = Technology.select(
        Technology.technology,
        NokiaSite.trs_release,
        fn.COUNT(1).alias('count')
    ).join(
        NokiaSite,
        on=(Technology.bit_value == NokiaSite.technology)
    ).group_by(
        Technology.technology,
        NokiaSite.trs_release
    ).order_by(
        Technology.technology,
        NokiaSite.trs_release
    ).objects()

    return rows


def trs_missing_build_code_summary():
    rows = Technology.select(
        Technology.technology,
        NokiaSite.trs_release,
        fn.COUNT(1).alias('count')
    ).join(
        NokiaSite,
        on=(Technology.bit_value == NokiaSite.technology)
    ).where(
        NokiaSite.build_code.is_null(True)
    ).group_by(
        Technology.technology,
        NokiaSite.trs_release
    ).order_by(
        Technology.technology,
        NokiaSite.trs_release
    ).objects()

    return rows


def trs_missing_template_summary():
    not_in = TransmissionTemplate.select(
        TransmissionTemplate.version).distinct()
    rows = Technology.select(
        Technology.technology,
        NokiaSite.trs_release,
        fn.COUNT(1).alias('count')
    ).join(
        NokiaSite,
        on=(Technology.bit_value == NokiaSite.technology)
    ).where(
        NokiaSite.trs_release.not_in(not_in)
    ).group_by(
        Technology.technology,
        NokiaSite.trs_release
    ).order_by(
        Technology.technology,
        NokiaSite.trs_release
    ).objects()

    return rows


'''
################################################################################
rnw dashboard
################################################################################
'''


class RnwDashboardSchema(Schema):

    technology = fields.Str()
    radio_release = fields.Str(data_key='rnwRelease')
    count = fields.Int()


rnw_dashboard_schema = RnwDashboardSchema()
rnw_dashboards_schema = RnwDashboardSchema(many=True)


def rnw_sw_summary():
    rows = Technology.select(
        Technology.technology,
        NokiaSite.radio_release,
        fn.COUNT(1).alias('count')
    ).join(
        NokiaSite,
        on=(Technology.bit_value == NokiaSite.technology)
    ).group_by(
        Technology.technology,
        NokiaSite.radio_release
    ).order_by(
        Technology.technology,
        NokiaSite.radio_release
    ).objects()

    return rows


'''
################################################################################
information_schema fields definitions 
################################################################################
'''


class InfoSchemaFieldsDefinitionsSchema(Schema):

    schema_name = fields.Str()
    table_name = fields.Str()
    table_type = fields.Str()
    column = fields.Str()
    default = fields.Str()
    nullable = fields.Str()
    data_type = fields.Str()


infoschema_field_definition_schema = InfoSchemaFieldsDefinitionsSchema()
infoschema_field_definitions_schema = InfoSchemaFieldsDefinitionsSchema(
    many=True)


def info_schema_field_definitions():
    rows = Columns.select(
        Tables.table_schema.alias('schema_name'),
        Tables.table_name,
        fn.REPLACE(Tables.table_type, 'BASE ', '').alias('table_type'),
        Columns.column_name.alias('column'),
        Columns.column_default.alias('default'),
        Columns.is_nullable.alias('nullable'),
        Columns.data_type
    ).join(
        Tables,
        on=((Columns.table_schema == Tables.table_schema) &
            (Columns.table_name == Tables.table_name))
    ).where(
        (Tables.table_schema.not_in(
            ('information_schema', 'pg_catalog', 'public'))) &
        ~(Tables.table_name.regexp('^vsData'))
    ).order_by(
        Tables.table_schema,
        Tables.table_name,
        Columns.ordinal_position
    ).objects()

    return rows
