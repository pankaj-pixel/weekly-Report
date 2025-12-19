import json
import logging
from dataclasses import dataclass
from dataclasses import fields as dataclass_fields

from common.database import db, peewee_db
from common.database.model import BaseDataModel, BaseTable
from common.utils.format import pretty_sorted_json
from marshmallow import Schema, fields, pre_dump, pre_load
from peewee import (AutoField, CompositeKey, ForeignKeyField, IntegerField,
                    Model, TextField, fn)
from playhouse.postgres_ext import ArrayField, JSONField
from psycopg2.sql import SQL, Identifier, Literal, Placeholder

logger = logging.getLogger()

DB_SCHEMA = 'tefuk'


class ORMModel(Model):
    class Meta:
        database = peewee_db
        schema = DB_SCHEMA


'''
################################################################################
tefuk.t_bts_hardware table
################################################################################
'''


class BtsHardwareTemplateSchema(Schema):
    q_code = fields.Str()
    bts_type = fields.Int()
    technology = fields.Int()
    bands = fields.Int()
    dn_mask = fields.Str()
    data = fields.Str()
    version = fields.Str()
    adaptation = fields.Str()


@dataclass
class BtsHardwareTemplateModel(BaseDataModel):
    __schema__ = BtsHardwareTemplateSchema

    q_code: str
    bts_type: int
    technology: int
    bands: int
    dn_mask: str
    data: str
    version: str
    adaptation: str


class BtsHardwareTemplateTable(BaseTable):
    __db_table__ = 't_bts_hardware'
    __db_schema__ = 'tefuk'
    __model__ = BtsHardwareTemplateModel


'''
################################################################################
tefuk.nok_build_codes view
################################################################################
'''


class NokiaBuildCodesSchema(Schema):
    anchor_dn = fields.Str()
    dn = fields.Str()
    build_code = fields.Str()
    technology = fields.Int()
    site_dn = fields.Str()
    trs_release = fields.Str()
    radio_release = fields.Str()


@dataclass
class NokiaBuildCodesModel(BaseDataModel):
    __schema__ = NokiaBuildCodesSchema

    anchor_dn: str
    dn: str
    build_code: str
    technology: int
    site_dn: str
    trs_release: str
    radio_release: str


class NokiaBuildCodesView(BaseTable):
    __db_table__ = 'nok_build_codes'
    __db_schema__ = 'tefuk'
    __model__ = NokiaBuildCodesModel


'''
################################################################################
tefuk.t_sran_transmission table
################################################################################
'''


class SranTrsTemplateSchema(Schema):
    adaptation = fields.Str()
    build_mask = fields.Str()
    class_abbr = fields.Str()
    data = fields.Dict()
    design_label = fields.Str()
    design_version = fields.Str()
    dn_mask = fields.Str()
    technology = fields.Int()
    version = fields.Str()

    class Meta:
        ordered = True

    @pre_dump
    def dictify_data_out(self, out_data, **kwargs):
        if isinstance(out_data.data, str):
            out_data.data = json.loads(out_data.data)
        return out_data

    @pre_load
    def dictify_data_in(self, in_data, **kwargs):
        if isinstance(in_data['data'], str):
            in_data['data'] = json.loads(in_data['data'])
        return in_data


trs_template_schema = SranTrsTemplateSchema()
trs_templates_schema = SranTrsTemplateSchema(many=True)


class TrsTemplate(ORMModel):
    adaptation = TextField()
    build_mask = TextField()
    class_abbr = TextField()
    data = JSONField()
    design_label = TextField()
    design_version = TextField()
    dn_mask = TextField()
    technology = IntegerField()
    version = TextField()

    class Meta:
        table_name = 't_sran_transmission'


@dataclass
class SranTrsTemplateModel(BaseDataModel):
    __schema__ = SranTrsTemplateSchema

    adaptation: str
    build_mask: str
    class_abbr: str
    data: dict
    design_label: str
    design_version: str
    dn_mask: str
    technology: int
    version: str

    @property
    def index(self):
        index = [item.name for item in dataclass_fields(self)]
        index.remove('data')
        return index

    @property
    def update_index(self):
        index = [item.name for item in dataclass_fields(self)]
        index.remove('data')
        index.remove('design_label')
        index.remove('design_version')
        return index


class SranTrsTemplateTable(BaseTable):
    __db_table__ = 't_sran_transmission'
    __db_schema__ = 'tefuk'
    __model__ = SranTrsTemplateModel

    def exists(self, binds, where_fields):
        result = self.select(binds, where_fields)
        return len(result) == 1

    def insert(self, binds):
        if isinstance(binds.get('data', {}), dict):
            binds['data'] = pretty_sorted_json(binds['data'])
        return super().insert(binds)

    def update(self, binds, update_fields, where_fields):
        if isinstance(binds.get('data', {}), dict):
            binds['data'] = pretty_sorted_json(binds['data'])
        return super().update(binds, update_fields, where_fields)

    def _filter(self, fields, anonymous=False):
        filter_fields = {field.split('::')[0] for field in fields}
        filter_conditions = {}
        for field in fields:
            items = field.split('::')
            if len(items) > 1:
                filter_conditions.update({items[0]: items[1]})
            else:
                filter_conditions.update({items[0]: '='})
        table_fields = set(self._columns)
        filter_on = table_fields.intersection(filter_fields)
        return [
            SQL(' ').join([
                Identifier(value) if anonymous else
                Identifier(self.__db_table__, value),
                SQL(filter_conditions.get(value, '~')) if value == 'build_mask' else
                SQL(filter_conditions.get(value, '&')) if value == 'technology' and filter_conditions.get(value, "=") == '&' else
                SQL(filter_conditions.get(value, '=')),
                SQL(' ').join([
                    Placeholder(name=value),
                    SQL('> 0')
                ]) if value == 'technology' and filter_conditions.get(value, "=") == '&' else
                Placeholder(name=value)
            ])
            for value in sorted(filter_on)
        ]

    def deserialise(self, rows):
        deserialised = self.payload(rows)
        return [self.model(**item) for item in deserialised]


class TransmissionTemplate(ORMModel):
    adaptation = TextField()
    build_mask = TextField()
    class_abbr = TextField()
    data = JSONField()
    design_label = TextField()
    design_version = TextField()
    dn_mask = TextField()
    technology = IntegerField()
    version = TextField()

    class Meta:
        table_name = 't_sran_transmission'
        primary_key = CompositeKey(
            'class_abbr',
            'build_mask',
            'dn_mask',
            'technology',
            'adaptation',
            'version'
        )


'''
################################################################################
tefuk.s_sran_transmission table
################################################################################
'''


class SranTrsTemplateStagingTable(SranTrsTemplateTable):
    __db_table__ = 's_sran_transmission'


'''
################################################################################
tefuk.t_radio table
################################################################################
'''


class RadioTemplateSchema(Schema):
    operator = fields.Int()
    class_abbr = fields.Str()
    dn_mask = fields.Str()
    data = fields.Dict()
    version = fields.Str()
    adaptation = fields.Str()
    design_version = fields.Str()
    design_label = fields.Str()
    domain = fields.Int()

    class Meta:
        ordered = True

    @pre_dump
    def dictify_data_out(self, out_data, **kwargs):
        if isinstance(out_data.data, str):
            out_data.data = json.loads(out_data.data)
        return out_data

    @pre_load
    def dictify_data_in(self, in_data, **kwargs):
        if isinstance(in_data['data'], str):
            in_data['data'] = json.loads(in_data['data'])
        return in_data


radio_template_schema = RadioTemplateSchema()
radio_templates_schema = RadioTemplateSchema(many=True)


class RadioTemplate(ORMModel):
    operator = IntegerField()
    class_abbr = TextField()
    dn_mask = TextField()
    data = JSONField()
    version = TextField()
    adaptation = TextField()
    design_version = TextField()
    design_label = TextField()
    domain = IntegerField()

    class Meta:
        table_name = 't_radio'
        primary_key = CompositeKey(
            'operator', 'class_abbr', 'dn_mask', 'adaptation', 'version',
            'design_version', 'design_label')


'''
################################################################################
tefuk.t_equipment table
################################################################################
'''


class EquipmentTemplateSchema(Schema):
    operator = fields.Int()
    q_code = fields.Str()
    bands = fields.Int()
    class_abbr = fields.Str()
    dn_mask = fields.Str()
    data = fields.Dict()
    version = fields.Str()
    adaptation = fields.Str()
    reference = fields.Str(allow_none=True)

    class Meta:
        ordered = True

    @pre_dump
    def dictify_data_out(self, out_data, **kwargs):
        if isinstance(out_data.data, str):
            out_data.data = json.loads(out_data.data)
        return out_data

    @pre_load
    def dictify_data_in(self, in_data, **kwargs):
        if isinstance(in_data['data'], str):
            in_data['data'] = json.loads(in_data['data'])
        return in_data


equipment_template_schema = EquipmentTemplateSchema()
equipment_templates_schema = EquipmentTemplateSchema(many=True)


class EquipmentTemplate(ORMModel):
    operator = TextField()
    q_code = TextField()
    bands = IntegerField()
    class_abbr = TextField()
    dn_mask = TextField()
    data = JSONField()
    version = TextField()
    adaptation = TextField()
    reference = TextField(null=True)

    class Meta:
        table_name = 't_equipment'
        primary_key = CompositeKey(
            'operator', 'q_code', 'bands', 'class_abbr', 'dn_mask',
            'adaptation', 'version')


'''
################################################################################
tefuk.trs_build_code_matrix table
################################################################################
'''


class NokiaTrsBuildCodeMatrixSchema(Schema):
    id = fields.Int()
    technology = fields.Int()
    release = fields.Str()
    release_regex = fields.Str()
    design_version = fields.Str()
    build_code = fields.Str()
    template_keys = fields.List(fields.Str())


build_code_matrix_schema = EquipmentTemplateSchema()
build_code_matrixes_schema = EquipmentTemplateSchema(many=True)


class BuildCodeMatrix(ORMModel):
    id = AutoField()
    technology = IntegerField()
    release = TextField()
    release_regex = TextField()
    design_version = TextField()
    build_code = TextField()
    template_keys = ArrayField(TextField)

    class Meta:
        table_name = 'trs_build_code_matrix'


class TrsTemplateSetSchema(Schema):
    technology = fields.Int()
    build_code = fields.Str()
    release = fields.Str()
    design_version = fields.Str()
    class_abbr = fields.Str()
    dn_mask = fields.Str()
    data = fields.Dict()
    version = fields.Str()
    adaptation = fields.Str()
    design_label = fields.Str()


trs_template_set_schema = TrsTemplateSetSchema()
trs_templates_set_schema = TrsTemplateSetSchema(many=True)


def trs_template_set(technology=None, build_code=None, release=None, design_version=None):
    where = (
        (TrsTemplate.version.regexp(BuildCodeMatrix.release_regex)) &
        (TrsTemplate.design_version == BuildCodeMatrix.design_version) &
        (TrsTemplate.technology.bin_and(BuildCodeMatrix.technology) > 0)
    )

    if technology is not None:
        where = (where & (BuildCodeMatrix.technology.bin_and(technology) > 0))

    if build_code is not None:
        where = (where & (BuildCodeMatrix.build_code == build_code))

    if release is not None:
        where = (where & (BuildCodeMatrix.release == release))

    if design_version is not None:
        where = (where & (BuildCodeMatrix.design_version == design_version))

    templates = BuildCodeMatrix.select(
        BuildCodeMatrix.technology,
        BuildCodeMatrix.build_code,
        BuildCodeMatrix.release,
        BuildCodeMatrix.design_version,
        TrsTemplate.class_abbr,
        TrsTemplate.dn_mask,
        TrsTemplate.data,
        TrsTemplate.version,
        TrsTemplate.adaptation,
        TrsTemplate.design_label
    ).join(
        TrsTemplate,
        on=(fn.CONCAT_WS(
            '::',
            TrsTemplate.dn_mask,
            TrsTemplate.class_abbr,
            TrsTemplate.design_label
        ) == fn.ANY(BuildCodeMatrix.template_keys))
    ).where(where).order_by(TrsTemplate.dn_mask).objects()

    return templates


@dataclass
class NokiaTrsBuildCodeMatrixModel(BaseDataModel):
    __schema__ = NokiaTrsBuildCodeMatrixSchema

    id: int
    technology: int
    release: str
    release_regex: str
    design_version: str
    build_code: str
    template_keys: list


class NokiaTrsBuildCodeMatrixTable(BaseTable):
    __db_table__ = 'trs_build_code_matrix'
    __db_schema__ = 'tefuk'
    __model__ = NokiaTrsBuildCodeMatrixModel
    __auto_generated_columns__ = ['id']


'''
################################################################################
site config virtual view
################################################################################
'''


class SiteConfigSchema(Schema):
    dn = fields.Str()
    enb_name = fields.Str()
    radio_build_code = fields.Str()
    trs_build_code = fields.Str()
    quantum_code = fields.Str()


@dataclass
class SiteConfigModel(BaseDataModel):
    __schema__ = SiteConfigSchema

    dn: str
    enb_name: str
    radio_build_code: str
    trs_build_code: str
    quantum_code: str


class SiteConfigVirtualView(BaseTable):
    __db_table__ = ''
    __db_schema__ = ''
    __model__ = SiteConfigModel

    def _select_sql(self, where_fields, limit, order_by, order):
        sql = SQL('''select
    nok_mrbts.dn,
    nok_lnbts.parameters::json ->> 'enbName'::text as enb_name,
    nok_mrbts.parameters::json ->> 'neType'::text as radio_build_code,
    nok_tnl.parameters::json ->> 'userLabel'::text as trs_build_code,
    nok_hw.parameters::json ->> 'locationName'::text as quantum_code
from
    cmbulk.nok_mrbts
join cmbulk.nok_lnbts on
    nok_mrbts.dn = nok_lnbts.root_dn
    and nok_mrbts.source = nok_lnbts.source
join cmbulk.nok_tnl on
    nok_mrbts.dn = nok_tnl.root_dn
    and nok_mrbts.source = nok_tnl.source
join cmbulk.nok_hw on
    nok_mrbts.dn = nok_hw.root_dn
    and nok_mrbts.source = nok_hw.source
where
    substring(nok_mrbts.parameters::json ->> 'neType'::text
        from '^(?:[A-Z0-9]{4}_){3}[A-Z0-9]{4}') = %(radio_build_code)s
    and substring(nok_tnl.parameters::json ->> 'userLabel'::text
        from '^[A-Z0-9_a-z]{52}') = %(trs_build_code)s
    and nok_hw.parameters::json ->> 'locationName'::text ~ %(quantum_code)s
order by dn asc;''')

        return sql


'''
################################################################################
tefuk.nok_radio_build_codes table
################################################################################
'''


class NokiaRadioCodeSchema(Schema):
    id = fields.Int()
    technology = fields.Int()
    position = fields.Int()
    character = fields.Str()
    label = fields.Str()


@dataclass
class NokiaRadioCodeModel(BaseDataModel):
    __schema__ = NokiaRadioCodeSchema

    id: int
    technology: int
    position: int
    character: str
    label: str


class NokiaRadioCodeTable(BaseTable):
    __db_table__ = 'nok_radio_build_codes'
    __db_schema__ = 'tefuk'
    __model__ = NokiaRadioCodeModel
    __auto_generated_columns__ = ['id']


'''
################################################################################
tefuk.special_event_templates table
################################################################################
'''


class NokiaSpecialEventTemplateSchema(Schema):
    id = fields.Int()
    technology = fields.Int()
    template_code = fields.Str()
    raml = fields.Str()


@dataclass
class NokiaSpecialEventTemplateModel(BaseDataModel):
    __schema__ = NokiaSpecialEventTemplateSchema

    id: int
    technology: int
    template_code: str
    raml: str


class NokiaSpecialEventTemplateTable(BaseTable):
    __db_table__ = 'special_event_templates'
    __db_schema__ = 'tefuk'
    __model__ = NokiaSpecialEventTemplateModel
    __auto_generated_columns__ = ['id']

    def _filter(self, fields, anonymous=False):
        filter_fields = set(fields)
        table_fields = set(self._columns)
        filter_on = table_fields.intersection(filter_fields)
        return [
            SQL('lower({db_field}) = lower({bind_field})').format(
                db_field=Identifier(self.__db_table__, field),
                bind_field=Placeholder(name=field)
            )
            if field == 'template_code' else
            SQL('{db_field} = {bind_field}').format(
                db_field=Identifier(self.__db_table__, field),
                bind_field=Placeholder(name=field)
            )
            for field in sorted(filter_on)
        ]


'''
################################################################################
tefuk.nok_sites materialized view
################################################################################
'''


class NokiaSiteSchema(Schema):
    anchor_dn = fields.Str()
    dn = fields.Str()
    build_code = fields.Str()
    technology = fields.Int()
    site_dn = fields.Str()
    site_release = fields.Str()
    trs_release = fields.Str()
    radio_release = fields.Str()


nokia_site_schema = NokiaSiteSchema()
nokia_sites_schema = NokiaSiteSchema(many=True)


class NokiaSite(ORMModel):
    anchor_dn = IntegerField()
    dn = IntegerField()
    build_code = TextField()
    technology = IntegerField()
    site_dn = TextField()
    site_release = TextField()
    trs_release = TextField()
    radio_release = TextField()

    class Meta:
        table_name = 'nok_sites'
        primary_key = False
