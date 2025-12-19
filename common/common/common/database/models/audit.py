
import json
import logging
from dataclasses import dataclass
from dataclasses import fields as dataclass_fields
from datetime import datetime

from common.database import db
from common.database.model import BaseDataModel, BaseTable
from marshmallow import Schema, fields, pre_dump, pre_load
from psycopg2.sql import SQL, Identifier, Literal, Placeholder

logger = logging.getLogger()


'''
################################################################################
history compare virtual view
################################################################################
'''


class HistoryCompareViewSchema(Schema):
    node_name = fields.Str(data_key='nodeName')
    object_class = fields.Str(data_key='objectClass')
    object_instance = fields.Str(data_key='objectInstance')
    parameter = fields.Str()
    old_value = fields.Str(data_key='historyValue')
    new_value = fields.Str(data_key='currentValue')
    scripts_created = fields.Str(data_key='scriptsCreated')


@dataclass
class HistoryCompareViewModel(BaseDataModel):
    __schema__ = HistoryCompareViewSchema

    node_name: str
    object_class: str
    object_instance: str
    parameter: str
    old_value: str
    new_value: str
    scripts_created: str


class HistoryCompareView(BaseTable):
    __db_table__ = 'history'
    __db_schema__ = 'cmbulk'
    __model__ = HistoryCompareViewModel

    def _select_sql(self, where_fields, limit, order_by, order):
        sql = SQL('''SELECT
            snap.reference as node_name,
            substring(comp.table_name from 'cmbulk."(.+)"') as object_class,
            comp.instance as object_instance,
            comp.par as parameter,
            comp.old_value,
            comp.new_value,
            concat_ws(
                ' ',
                'week', date_part('week', snap.created)
            ) as scripts_created
        FROM
            toolkit.snapshot snap
            join cmbulk.history_compare comp using (id)
        ORDER BY 1, 2, 3, 4''')
        return sql


'''
################################################################################
cmbulk.history table
################################################################################
'''


class HistorySchema(Schema):
    id = fields.Str()
    table_name = fields.Str()
    keys = fields.List(fields.Str())
    data = fields.Dict()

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


@dataclass
class HistoryModel(BaseDataModel):
    __schema__ = HistorySchema

    id: str
    table_name: str
    keys: list
    data: dict


class HistoryTable(BaseTable):
    __db_table__ = 'history'
    __db_schema__ = 'cmbulk'
    __model__ = HistoryModel

    def insert_with_values(self, values):
        sql = SQL('''INSERT INTO {table_name} ("id", "keys", "table_name", "data") 
VALUES {placeholder} RETURNING "id";''')
        pars = {
            'table_name': self.db_fq_table,
            'placeholder': Placeholder()
        }
        sql = sql.format(**pars)
        logger.debug(sql.as_string(db._connection()))
        values = [(item[0], item[1], item[2], item[3]) for item in values]
        result = db.execute_with_values(sql=sql, values=values)
        return result


'''
################################################################################
cmbulk.history_compare table
################################################################################
'''


class HistoryCompareSchema(Schema):
    id = fields.Integer()
    table_name = fields.Str(data_key='tableName')
    instance = fields.Str()
    par = fields.Str(data_key='key')
    old_value = fields.Str(data_key='history')
    new_value = fields.Str(data_key='current')


@dataclass
class HistoryCompareModel(BaseDataModel):
    __schema__ = HistoryCompareSchema

    id: int
    table_name: str
    instance: str
    par: str
    old_value: str
    new_value: str


class HistoryCompareTable(BaseTable):
    __db_table__ = 'history_compare'
    __db_schema__ = 'cmbulk'
    __model__ = HistoryCompareModel

    def insert_with_values(self, values):
        sql = SQL('''INSERT INTO {table_name} ("id", "table_name", "instance",
"par", "old_value", "new_value") VALUES {placeholder} RETURNING "id";''')
        pars = {
            'table_name': self.db_fq_table,
            'placeholder': Placeholder()
        }
        sql = sql.format(**pars)
        logger.debug(sql.as_string(db._connection()))
        values = [(item[0], item[1], item[2], item[3], item[4], item[5])
                  for item in values]
        result = db.execute_with_values(sql=sql, values=values)
        return result


'''
################################################################################
toolkit.snapshot table
################################################################################
'''


class SnapshotSchema(Schema):
    id = fields.Integer()
    reference = fields.Str()
    table_name = fields.Str(data_key='tableName')
    created = fields.DateTime()
    compared = fields.Boolean()


@dataclass
class SnapshotModel(BaseDataModel):
    __schema__ = SnapshotSchema

    id: int
    reference: str
    table_name: str
    created: datetime
    compared: bool


class SnapshotTable(BaseTable):
    __db_table__ = 'snapshot'
    __db_schema__ = 'toolkit'
    __model__ = SnapshotModel
    __auto_generated_columns__ = ['id']


'''
################################################################################
audit scope virtual view
################################################################################
'''


class AuditScopeSchema(Schema):
    target_table = fields.Str()
    audit_name = fields.Str()
    parameters = fields.Str()
    vendor = fields.Int()


@dataclass
class AuditScopeModel(BaseDataModel):
    __schema__ = HistoryCompareViewSchema

    target_table: str
    audit_name: str
    parameters: list
    vendor: int


class AuditScopeVirtualView(BaseTable):
    __db_table__ = 'definitions'
    __db_schema__ = 'audit'
    __model__ = AuditScopeModel

    def _select_sql(self, where_fields, limit, order_by, order):
        select = SQL('''SELECT
    vendor,
    replace(target_table, 'cmbulk.', '') as target_table,
    name as audit_name,
    array(
        select name from audit.parameters where definition_id = {table}.id
    ) as parameters
from
    {table_name}''').format(table_name=self.db_fq_table, table=self.db_table)
        where_clause = self._where(where_fields)

        sql = SQL(' ').join([
            select,
            where_clause,
            SQL('order by 1, 2 ASC;')
        ])

        return sql


'''
################################################################################
audit nokia network parameters virtual views
################################################################################
'''


class NetworkParametersSchema(Schema):
    anchor_dn = fields.Str()
    build_code = fields.Str()
    dn = fields.Str()
    class_abbr = fields.Str()
    version = fields.Str()
    adaptation = fields.Str()
    list_parameter = fields.Str(allow_none=True)
    item_index = fields.Str(allow_none=True)
    abbr_name = fields.Str(allow_none=True)
    value = fields.Str()


@dataclass
class NetworkParametersModel(BaseDataModel):
    __schema__ = NetworkParametersSchema

    anchor_dn: str
    build_code: str
    dn: str
    class_abbr: str
    version: str
    adaptation: str
    list_parameter: str
    item_index: str
    abbr_name: str
    value: str


class SimpleNetworkParametersVirtualView(BaseTable):
    __db_table__ = 'nok_build_codes'
    __db_schema__ = ''
    __model__ = NetworkParametersModel

    def _select_sql(self, where_fields, limit, order_by, order):
        pars = {
            'class_abbr': Literal(where_fields.get('class_abbr', 'CLASS_ABBR')),
            'table_name': Identifier(where_fields.get('table_name', 'table')),
            'technology': Literal(where_fields.get('technology', 0)),
            'par_comment': SQL(where_fields.get('par_comment', '--')),
            'parameters': Placeholder(name='parameters')
        }

        sql = SQL('''SELECT
    "nok_build_codes".anchor_dn,
    "nok_build_codes".build_code,
    b.dn,
    {class_abbr} as class_abbr,
    b.version,
    b.adaptation,
    null as list_parameter,
    null as item_index,
    b.key as abbr_name,
    b.value
FROM
    "tefuk"."nok_build_codes"
    JOIN (
    SELECT *
    FROM
        cmbulk.{table_name} nw,
        jsonb_each_text(nw.parameters::jsonb)
    WHERE
        value !~ '^{{'
        AND value !~ '^\\['
    ) b ON b.site_dn = "nok_build_codes".site_dn
WHERE
    "nok_build_codes".technology & {technology} > 0
    AND "nok_build_codes".build_code is not null
    {par_comment}AND b.key = ANY ({parameters});''')

        return sql.format(**pars)


class StructuredNetworkParametersVirtualView(BaseTable):
    __db_table__ = ''
    __db_schema__ = ''
    __model__ = NetworkParametersModel

    def _select_sql(self, where_fields, limit, order_by, order):
        pars = {
            'class_abbr': Literal(where_fields.get('class_abbr', 'CLASS_ABBR')),
            'table_name': Identifier(where_fields.get('table_name', 'table')),
            'technology': Literal(where_fields.get('technology', 0)),
            'par_comment': SQL(where_fields.get('par_comment', '--')),
            'parameters': Placeholder(name='parameters')
        }

        sql = SQL('''SELECT
    a.anchor_dn,
    a.build_code,
    b.dn,
    {class_abbr} as class_abbr,
    b.version,
    b.adaptation,
    b.list_parameter,
    b.item_index,
    b.abbr_name,
    b.value
FROM
    tefuk.nok_build_codes a
    JOIN (
    SELECT 
    	list_items.*,
    	items.key as abbr_name,
    	items.value as value
    FROM
        (
        SELECT
            list_pars.*,
            item_indexes.key as item_index,
            item_indexes.value as item_value
        FROM
            (
            SELECT
                nw.id,
                nw.dn,
                nw.version,
                nw.adaptation,
                nw.root_dn,
                nw.instance,
                nw.parameters,
                nw.source,
                nw.processed,
                pars.key as list_parameter,
                pars.value as list_value,
                nw.site_dn
            FROM
                cmbulk.{table_name} nw,
                jsonb_each_text(nw.parameters::jsonb) pars
            WHERE
                value ~ '^{{'
            ) list_pars,
            jsonb_each_text(list_pars.list_value::jsonb) item_indexes
        ) list_items,
        jsonb_each_text(list_items.item_value::jsonb) items
    ) b ON b.site_dn = a.site_dn
WHERE
    a.technology & {technology} > 0
    AND a.build_code is not null
    {par_comment}AND b.key = ANY ({parameters});''')

        return sql.format(**pars)


class ArrayNetworkParametersVirtualView(BaseTable):
    __db_table__ = ''
    __db_schema__ = ''
    __model__ = NetworkParametersModel

    def _select_sql(self, where_fields, limit, order_by, order):
        pars = {
            'class_abbr': Literal(where_fields.get('class_abbr', 'CLASS_ABBR')),
            'table_name': Identifier(where_fields.get('table_name', 'table')),
            'technology': Literal(where_fields.get('technology', 0)),
            'par_comment': SQL(where_fields.get('par_comment', '--')),
            'parameters': Placeholder(name='parameters')
        }

        sql = SQL('''SELECT
    a.anchor_dn,
    a.build_code,
    b.dn,
    {class_abbr} as class_abbr,
    b.version,
    b.adaptation,
    b.list_parameter,
    b.item_index,
    null as abbr_name,
    b.value
FROM
    tefuk.nok_build_codes a
    JOIN (
        SELECT
            list_pars.*,
            items.item_index,
            items.value
        FROM
            (
            SELECT
                nw.id,
                nw.dn,
                nw.version,
                nw.adaptation,
                nw.root_dn,
                nw.instance,
                nw.parameters,
                nw.source,
                nw.processed,
                pars.key as list_parameter,
                pars.value as list_value,
                nw.site_dn
            FROM
                cmbulk.{table_name} nw,
                jsonb_each_text(nw.parameters::jsonb) pars
            WHERE
                value ~ '^\\['
            ) list_pars,
	        jsonb_array_elements_text(list_pars.list_value::jsonb)
			with ordinality as items (value, item_index)
    ) b using (site_dn)
WHERE
    a.technology & {technology} > 0
    AND a.build_code is not null
    {par_comment}AND b.key = ANY ({parameters});''')

        return sql.format(**pars)


'''
################################################################################
audit nokia design parameters virtual views
################################################################################
'''


class DesignParametersSchema(Schema):
    build_code = fields.Str()
    dn_mask = fields.Str()
    class_abbr = fields.Str()
    design_label = fields.Str()
    version = fields.Str()
    adaptation = fields.Str()
    list_parameter = fields.Str(allow_none=True)
    item_index = fields.Str(allow_none=True)
    abbr_name = fields.Str(allow_none=True)
    value = fields.Str()


@dataclass
class DesignParametersModel(BaseDataModel):
    __schema__ = DesignParametersSchema

    build_code: str
    dn_mask: str
    class_abbr: str
    design_label: str
    version: str
    adaptation: str
    list_parameter: str
    item_index: str
    abbr_name: str
    value: str


class SimpleDesignParametersVirtualView(BaseTable):
    __db_table__ = ''
    __db_schema__ = ''
    __model__ = DesignParametersModel

    def _select_sql(self, where_fields, limit, order_by, order):
        pars = {
            'class_abbr': Literal(where_fields.get('class_abbr', 'CLASS_ABBR')),
            'technology': Literal(where_fields.get('technology', 0))
        }

        sql = SQL('''select 
	tbcm.build_code,
	design.*,
    null as list_parameter,
    null as item_index
from
    (
    	select 
			tst.dn_mask,
			tst.class_abbr,
			tst.design_label,
			tst."version",
			tst.adaptation,
			pars.key as abbr_name,
			pars.value
		from
		    tefuk.t_sran_transmission tst,
		    jsonb_each_text(tst.data::jsonb) pars
		where
			technology & {technology} > 0
			and	tst.class_abbr = {class_abbr}
			and value !~ '^{{'
		   	AND value !~ '^\\['
    ) design
    join tefuk.trs_build_code_matrix tbcm 
        on concat_ws('::', design.dn_mask, 
            design.class_abbr, 
            design.design_label) = any(tbcm.template_keys);''')

        return sql.format(**pars)


class StructuredDesignParametersVirtualView(BaseTable):
    __db_table__ = ''
    __db_schema__ = ''
    __model__ = DesignParametersModel

    def _select_sql(self, where_fields, limit, order_by, order):
        pars = {
            'class_abbr': Literal(where_fields.get('class_abbr', 'CLASS_ABBR')),
            'technology': Literal(where_fields.get('technology', 0))
        }

        sql = SQL('''select
	list_items.build_code,
	list_items.dn_mask,
	list_items.class_abbr,
	list_items.design_label,
	list_items."version",
	list_items.adaptation,
	list_items.list_parameter,
	list_items.item_index,
	items.key as abbr_name,
	items.value as value
from
	(select 
		list_pars.build_code,
		list_pars.dn_mask,
		list_pars.class_abbr,
		list_pars.design_label,
		list_pars."version",
		list_pars.adaptation,
		list_pars.list_parameter,
		list_pars.list_value,
		item_indexes.key as item_index,
		item_indexes.value as item_value
	from 
		(select 
			tbcm.build_code,
			design.*
		from
		    (
		    	select 
					tst.dn_mask,
					tst.class_abbr,
					tst.design_label,
					tst."version",
					tst.adaptation,
					pars.key as list_parameter,
					pars.value as list_value
				from
				    tefuk.t_sran_transmission tst,
				    jsonb_each_text(tst.data::jsonb) pars
				where
					technology & {technology} > 0
			        and	tst.class_abbr = {class_abbr}
					and value ~ '^{{'
		    ) design
		    join tefuk.trs_build_code_matrix tbcm 
		        on concat_ws('::', design.dn_mask, design.class_abbr, design.design_label) = any(tbcm.template_keys)
		) list_pars,
		jsonb_each_text(list_pars.list_value::jsonb) item_indexes
	) list_items,
	jsonb_each_text(list_items.item_value::jsonb) items;''')

        return sql.format(**pars)


class ArrayDesignParametersVirtualView(BaseTable):
    __db_table__ = ''
    __db_schema__ = ''
    __model__ = DesignParametersModel

    def _select_sql(self, where_fields, limit, order_by, order):
        pars = {
            'class_abbr': Literal(where_fields.get('class_abbr', 'CLASS_ABBR')),
            'technology': Literal(where_fields.get('technology', 0))
        }

        sql = SQL('''select 
	list_pars.build_code,
	list_pars.dn_mask,
	list_pars.class_abbr,
	list_pars.design_label,
	list_pars."version",
	list_pars.adaptation,
	list_pars.list_parameter,
	items.item_index,
	null as abbr_name,
	items.list_value as value
from 
	(select 
		tbcm.build_code,
		design.*
	from
	    (
	    	select 
				tst.dn_mask,
				tst.class_abbr,
				tst.design_label,
				tst."version",
				tst.adaptation,
				pars.key as list_parameter,
				pars.value as list_value
			from
			    tefuk.t_sran_transmission tst,
			    jsonb_each_text(tst.data::jsonb) pars
			where
                technology & {technology} > 0
                and	tst.class_abbr = {class_abbr}
				and value ~ '^\\['
	    ) design
	    join tefuk.trs_build_code_matrix tbcm 
	        on concat_ws('::', design.dn_mask, design.class_abbr, design.design_label) = any(tbcm.template_keys)
	) list_pars,
	jsonb_array_elements_text(list_pars.list_value::jsonb)
	with ordinality as items (list_value, item_index);''')

        return sql.format(**pars)


'''
################################################################################
audit.nok_discrepancies table
################################################################################
'''


class NokDiscrepanciesSchema(Schema):
    id = fields.Str()
    audit_name = fields.Str()
    class_abbr = fields.Str()
    dn = fields.Str()
    build_code = fields.Str()
    build_mask = fields.Str()
    abbr_name = fields.Str()
    network_ui_value = fields.Str()
    ui_mapped_value = fields.Str()
    network_value = fields.Str()
    design_value = fields.Str()
    aligned = fields.Boolean()


@dataclass
class NokDiscrepanciesModel(BaseDataModel):
    __schema__ = NokDiscrepanciesSchema

    id: str
    audit_name: str
    class_abbr: str
    dn: str
    build_code: str
    build_mask: str
    abbr_name: str
    network_ui_value: str
    ui_mapped_value: str
    network_value: str
    design_value: str
    aligned: bool


class NokDiscrepanciesTable(BaseTable):
    __db_table__ = 'nok_discrepancies'
    __db_schema__ = 'audit'
    __model__ = NokDiscrepanciesModel


'''
################################################################################
audit.definition table
################################################################################
'''


class RuleDefinitionSchema(Schema):
    id = fields.Int()
    group = fields.Str()
    name = fields.Str()
    target_table = fields.Str(data_key='targetTable')
    vendor = fields.Int()


@dataclass
class RuleDefinitionModel(BaseDataModel):
    __schema__ = RuleDefinitionSchema

    id: int
    group: str
    name: str
    target_table: str
    vendor: int


class RuleDefinitionTable(BaseTable):
    __db_table__ = 'definitions'
    __db_schema__ = 'audit'
    __model__ = RuleDefinitionModel
    __auto_generated_columns__ = ['id']


'''
################################################################################
audit.parameter table
################################################################################
'''


class RuleParameterSchema(Schema):
    id = fields.Int()
    definition_id = fields.Int(data_key='definitionId')
    name = fields.Str()
    expected_value = fields.Str(data_key='expectedValue')
    condition = fields.Int()
    name_filter = fields.Str(data_key='nameFilter')
    instance_filter = fields.Str(data_key='instanceFilter', allow_none=True)
    parameter_filters = fields.Str(
        data_key='parameterFilters', allow_none=True)


@dataclass
class RuleParameterModel(BaseDataModel):
    __schema__ = RuleParameterSchema

    id: int
    definition_id: int
    name: str
    expected_value: str
    condition: int
    name_filter: str
    instance_filter: str
    parameter_filters: str

    @property
    def index(self):
        index = [item.name for item in dataclass_fields(self)]
        index.remove('expected_value')
        index.remove('condition')
        return index


class RuleParameterTable(BaseTable):
    __db_table__ = 'parameters'
    __db_schema__ = 'audit'
    __model__ = RuleParameterModel
    __auto_generated_columns__ = ['id']

    def parent(self, audit_id):
        table = RuleDefinitionTable()
        rows = table.select({'id': audit_id}, ['id'])
        if len(rows) > 0:
            return rows.pop()
        return None


'''
################################################################################
audit.condition table
################################################################################
'''


class RuleConditionSchema(Schema):
    id = fields.Int()
    label = fields.Str()
    function = fields.Str()


@dataclass
class RuleConditionModel(BaseDataModel):
    __schema__ = RuleConditionSchema

    id: int
    label: str
    function: str


class RuleConditionTable(BaseTable):
    __db_table__ = 'conditions'
    __db_schema__ = 'audit'
    __model__ = RuleConditionModel


'''
################################################################################
audit.filter table
################################################################################
'''


class RuleFilterSchema(Schema):
    id = fields.Int()
    name = fields.Str()
    expected_value = fields.Str(data_key='expectedValue')
    condition = fields.Int()
    description = fields.Str()


@dataclass
class RuleFilterModel(BaseDataModel):
    __schema__ = RuleFilterSchema

    id: int
    name: str
    expected_value: str
    condition: int
    description: str


class RuleFilterTable(BaseTable):
    __db_table__ = 'filters'
    __db_schema__ = 'audit'
    __model__ = RuleFilterModel
    __auto_generated_columns__ = ['id']


'''
################################################################################
rule summary virtual view
################################################################################
'''


class RuleRulesSchema(Schema):
    audit_group = fields.Str(data_key='auditGroup')
    audit_name = fields.Str(data_key='auditName')
    target_table = fields.Str(data_key='targetTable')
    vendor = fields.Int()
    id = fields.Int()
    name = fields.Str()
    expected_value = fields.Str(data_key='expectedValue')
    condition = fields.Int()
    condition_label = fields.Str(data_key='conditionLabel')
    name_filter = fields.Str(data_key='nameFilter')
    instance_filter = fields.Str(data_key='instanceFilter', allow_none=True)
    parameter_filters = fields.Str(
        data_key='parameterFilters', allow_none=True)


class RuleRulesXlsSchema(Schema):
    audit_group = fields.Str(data_key='Scope')
    audit_name = fields.Str(data_key='ManagedObject')
    name = fields.Str(data_key='Parameter')
    expected_value = fields.Str(data_key='Value')
    condition_label = fields.Str(data_key='TestCondition')
    name_filter = fields.Str(data_key='NameFilterExpression')
    instance_filter = fields.Str(
        data_key='Instance', allow_none=True)
    parameter_filters = fields.Str(
        data_key='ParameterFilterExpression',
        allow_none=True)


@dataclass
class RuleRulesModel(BaseDataModel):
    __schema__ = RuleRulesSchema

    audit_group: str
    audit_name: str
    target_table: str
    vendor: int
    id: int
    name: str
    expected_value: str
    condition: int
    condition_label: str
    name_filter: str
    instance_filter: str
    parameter_filters: str


class RuleRulesVirtualView(BaseTable):
    __db_table__ = ''
    __db_schema__ = ''
    __model__ = RuleRulesModel

    def _select_sql(self, where_fields, limit, order_by, order):
        sql = SQL('''SELECT
    definitions.group as audit_group,
    definitions.name as audit_name,
    definitions.target_table,
    definitions.vendor,
    parameters.id,
    parameters.name,
    parameters.expected_value,
    parameters.condition,
    conditions.label as "condition_label",
    parameters.name_filter,
    parameters.instance_filter,
    parameters.parameter_filters
FROM
    audit.definitions
    left join audit.parameters on
        definitions.id = parameters.definition_id
    left join audit.conditions on
        parameters.condition = conditions.id;''')
        return sql


'''
################################################################################
audit rules virtual view
################################################################################
'''


class AuditRulesSchema(Schema):
    name = fields.Str()
    target_table = fields.Str()
    par_to_test = fields.Str()
    value_to_test = fields.Str()
    par_condition = fields.Str()
    filter = fields.List(fields.Int())


@dataclass
class AuditRulesModel(BaseDataModel):
    __schema__ = AuditRulesSchema

    name: str
    target_table: str
    par_to_test: str
    value_to_test: str
    par_condition: str
    filter: list


class AuditRulesVirtualView(BaseTable):
    __db_table__ = ''
    __db_schema__ = ''
    __model__ = AuditRulesModel

    def _select_sql(self, where_fields, limit, order_by, order):
        where_clause = self._where(where_fields)
        order_by_clause = self._order_by(order_by, order)

        select = SQL('''SELECT
    audit_definitions.name,
    audit_definitions.target_table,
    audit_parameters.name as "par_to_test",
    audit_parameters.expected_value as "value_to_test",
    audit_conditions.label as "par_condition",
    audit_parameters.filters as "filter"
from
    reporting.audit_definitions
    join reporting.audit_parameters on
        audit_parameters.audit_id = audit_definitions.id
    join reporting.audit_conditions
        on audit_parameters.condition = audit_conditions.id)''')

        sql = SQL(' ').join([
            select, where_clause, order_by_clause
        ])

        return sql


'''
################################################################################
audit filters virtual view
################################################################################
'''


class AuditFiltersSchema(Schema):
    id = fields.Int()
    par_to_test = fields.Str()
    value_to_test = fields.Str()
    description = fields.Str()
    filter_condition = fields.Str()


@dataclass
class AuditFiltersModel(BaseDataModel):
    __schema__ = AuditFiltersSchema

    id: int
    par_to_test: str
    value_to_test: str
    description: str
    filter_condition: str


class AuditFiltersVirtualView(BaseTable):
    __db_table__ = 'definitions'
    __db_schema__ = 'audit'
    __model__ = AuditFiltersModel
    __auto_generated_columns__ = ['id']

    def _select_sql(self, where_fields, limit, order_by, order):
        sql = SQL('''SELECT
    audit_filters.id,
    audit_filters.name as "par_to_test",
    audit_filters.expected_value as "value_to_test",
    audit_filters.description as "description",
    audit_conditions.label as "filter_condition"
from
    reporting.audit_filters
    join reporting.audit_conditions
    on audit_filters.condition = audit_conditions.id;''')

        return sql


'''
################################################################################
audit.site_configuration view
################################################################################
'''


class EricssonSiteConfigSchema(Schema):
    MeContext_id = fields.Str()
    csr = fields.Str()
    baseband = fields.Bool()
    Tx_Type = fields.Str()


@dataclass
class EricssonSiteConfigModel(BaseDataModel):
    __schema__ = EricssonSiteConfigSchema

    MeContext_id: str
    csr: str
    baseband: bool
    Tx_Type: str


class EricssonSiteConfigView(BaseTable):
    __db_table__ = 'eri_site_configuration'
    __db_schema__ = 'audit'
    __model__ = EricssonSiteConfigModel


'''
################################################################################
audit.nok_audit_result table
################################################################################
'''


class NokAuditResultSchema(Schema):
    id = fields.Str()
    audit_name = fields.Str()
    class_abbr = fields.Str()
    dn = fields.Str()
    build_code = fields.Str()
    build_mask = fields.Str()
    abbr_name = fields.Str()
    network_ui_value = fields.Str()
    ui_mapped_value = fields.Str()
    network_value = fields.Str()
    design_value = fields.Str()
    aligned = fields.Boolean()


@dataclass
class NokAuditResultModel(BaseDataModel):
    __schema__ = NokAuditResultSchema

    id: str
    audit_name: str
    class_abbr: str
    dn: str
    build_code: str
    build_mask: str
    abbr_name: str
    network_ui_value: str
    ui_mapped_value: str
    network_value: str
    design_value: str
    aligned: bool


class NokAuditResultTable(BaseTable):
    __db_table__ = 'nok_audit_result'
    __db_schema__ = 'audit'
    __model__ = NokAuditResultModel
