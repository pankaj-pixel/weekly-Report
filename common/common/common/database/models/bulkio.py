import json
import logging
from dataclasses import dataclass
from dataclasses import fields as dataclass_fields
from datetime import datetime

from common.database import db, peewee_db
from common.database.model import BaseDataModel, BaseTable
from marshmallow import Schema, fields, pre_dump, pre_load
from peewee import (CompositeKey, DateTimeField, ForeignKeyField, IntegerField,
                    Model, TextField, fn)
from playhouse.postgres_ext import JSONField
from psycopg2.sql import SQL, Identifier, Literal, Placeholder

logger = logging.getLogger()

DB_SCHEMA = 'cmbulk'


class ORMModel(Model):
    class Meta:
        database = peewee_db
        schema = DB_SCHEMA


ASC = 'ASC'

'''
################################################################################
cmbulk.vsData table
################################################################################
'''


class CmbulkVsDataSchema(Schema):
    MeContext_id = fields.Integer()


@dataclass
class CmbulkVsDataModel(BaseDataModel):
    __schema__ = CmbulkVsDataSchema

    MeContext_id: str


class CmBulkVsDataTable(BaseTable):
    __db_table__ = '__'
    __db_schema__ = 'cmbulk'
    __model__ = CmbulkVsDataModel

    def select(self, binds=(), where_fields=[], limit=None, order_by=[],
               order=ASC):
        sql = self._select_sql(where_fields, limit, order_by, order)
        logger.debug(sql.as_string(db._connection()))
        result = db.query(sql, binds)
        return result

    def insert(self, binds):
        sql = self._insert_sql()
        logger.debug(sql)
        result = db.insert_with_return(sql, binds)
        return result

    def create(self, field_names):
        field_definitions = [
            {
                'name': field_name,
                'type': 'TEXT',
                'constraints': []
            } for field_name in field_names
        ]
        constraints = [
            {
                'id': f'cmbulk_{self.__db_table__}_pkey',
                'type': 'PRIMARY KEY',
                'refs': [field for field in field_names if field.endswith('_id')]
            }
        ]
        result = db.create_table(self.__db_table__, field_definitions,
                                 schema=self.__db_schema__, constraints=constraints)

        return result

    def add_column(self, tablename, columnname):
        db.add_column(tablename, columnname)

    def drop_column(self, tablename, columnname):
        db.drop_column(tablename, columnname)

    def _filter(self, fields, anonymous=False):
        filter_fields = {field.split('::')[0] for field in fields}
        filter_conditions = {}
        for field in fields:
            items = field.split('::')
            if len(items) > 1:
                filter_conditions.update({items[0]: items[1]})
            else:
                filter_conditions.update({items[0]: '='})
        table_fields = filter_fields
        filter_on = table_fields.intersection(filter_fields)
        return [
            SQL(' ').join([
                Identifier(value) if anonymous else
                Identifier(self.__db_table__, value),
                SQL(filter_conditions.get(value, "=")),
                Placeholder(name=value)
            ])
            for value in sorted(filter_on)
        ]


'''
################################################################################
cmbulk.nok table
################################################################################
'''


class CmbulkNokDataSchema(Schema):

    id = fields.Int()
    dn = fields.Str()
    adaptation = fields.Str()
    root_dn = fields.Str()
    version = fields.Str()
    instance = fields.Str()
    rdn = fields.Str()
    parameters = fields.Dict()
    source = fields.Str()
    processed = fields.DateTime()
    site_dn = fields.Str()

    class Meta:
        ordered = True

    @pre_dump
    def dictify_data_out(self, out_data, **kwargs):
        if isinstance(out_data.parameters, str):
            out_data.parameters = json.loads(out_data.parameters)
        return out_data

    @pre_load
    def dictify_data_in(self, in_data, **kwargs):
        if isinstance(in_data['parameters'], str):
            in_data['parameters'] = json.loads(in_data['parameters'])
        return in_data


@dataclass
class CmbulkNokDataModel(BaseDataModel):
    __schema__ = CmbulkNokDataSchema

    id: int
    dn: str
    adaptation: str
    root_dn: str
    version: str
    instance: str
    rdn: str
    parameters: str
    source: str
    processed: datetime
    site_dn: str


class CmBulkNokDataTable(BaseTable):
    __db_table__ = '__'
    __db_schema__ = 'cmbulk'
    __model__ = CmbulkNokDataModel
    __auto_generated_columns__ = ['id']

    def deserialise(self, rows):
        modelled = [self.model(**row) for row in rows]
        deserialised = self.payload(modelled)
        return [self.model(**item) for item in deserialised]

    def create(self):
        field_definitions = [
            {
                'name': 'id',
                'type': 'INTEGER',
                'constraints': [
                    'GENERATED ALWAYS AS IDENTITY'
                ]
            },
            {
                'name': 'dn',
                'type': 'TEXT',
                'constraints': [
                    'NOT NULL'
                ]
            },
            {
                'name': 'version',
                'type': 'TEXT',
                'constraints': []
            },
            {
                'name': 'adaptation',
                'type': 'TEXT',
                'constraints': []
            },
            {
                'name': 'root_dn',
                'type': 'TEXT',
                'constraints': []
            },
            {
                'name': 'instance',
                'type': 'TEXT',
                'constraints': []
            },
            {
                'name': 'rdn',
                'type': 'TEXT',
                'constraints': []
            },
            {
                'name': 'parameters',
                'type': 'TEXT',
                'constraints': []
            },
            {
                'name': 'source',
                'type': 'TEXT',
                'constraints': []
            },
            {
                'name': 'processed',
                'type': 'TIMESTAMP',
                'constraints': []
            },
            {
                'name': 'site_dn',
                'type': 'TEXT',
                'constraints': []
            }
        ]

        constraints = [
            {
                'id': f'cmbulk_{self.__db_table__}_pkey',
                'type': 'PRIMARY KEY',
                'refs': ['id']
            },
            {
                'id': f'cmbulk_{self.__db_table__}_unique',
                'type': 'UNIQUE',
                'refs': ['dn', 'source']
            }
        ]

        result = db.create_table(self.__db_table__, field_definitions,
                                 schema=self.__db_schema__, constraints=constraints)

        return result

    def truncate(self):
        db.truncate(self.__db_table__, self.__db_schema__)

    def insert_with_values(self, values):
        sql = SQL('''INSERT INTO {table_name} ("dn", "adaptation", "root_dn",
"version", "instance", "rdn", "parameters", "source", "processed", "site_dn") 
VALUES {placeholder} RETURNING "id";''')

        sql = sql.format(table_name=self.db_fq_table,
                         placeholder=Placeholder())

        template = "( %(dn)s, %(adaptation)s, %(root_dn)s, %(version)s, " \
                   "%(instance)s, %(rdn)s, %(parameters)s, %(source)s, " \
                   "%(processed)s, %(site_dn)s)"

        logger.debug(sql.as_string(db._connection()))
        result = db.execute_with_values(
            sql=sql, values=values, template=template)
        if result == []:
            logger.debug('Insert failed...')
        return result


class NokiaCM(ORMModel):
    id = IntegerField(primary_key=True)
    dn = TextField()
    adaptation = TextField()
    root_dn = TextField()
    version = TextField()
    instance = TextField()
    rdn = TextField()
    parameters = JSONField()
    source = TextField()
    processed = DateTimeField()
    site_dn = TextField()

    class Meta:
        table_name = 'nok_'
        primary_key = False


'''
################################################################################
cmbulk.administration table
################################################################################
'''


class CmbulkAdministrationSchema(Schema):

    vendor = fields.Int()
    table_name = fields.Str()
    managed_object_class = fields.Str()
    regexp = fields.Str(allow_none=True)
    source_filename = fields.Str()
    technology = fields.Int()


@ dataclass
class CmbulkAdministrationModel(BaseDataModel):
    __schema__ = CmbulkAdministrationSchema

    vendor: int
    table_name: str
    managed_object_class: str
    regexp: str
    source_filename: str
    technology: int


class CmBulkAdministrationTable(BaseTable):
    __db_table__ = 'administration'
    __db_schema__ = 'cmbulk'
    __model__ = CmbulkAdministrationModel
