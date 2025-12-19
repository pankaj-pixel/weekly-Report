import logging
from dataclasses import asdict, dataclass, fields, make_dataclass

from common.database import db
from marshmallow import EXCLUDE, Schema
from psycopg2.sql import SQL, Identifier, Literal, Placeholder

DESC = 'DESC'
ASC = 'ASC'

logger = logging.getLogger()


class TableRowData(dict):
    def __init__(self, table_name, **kwargs):
        self.table_name = table_name
        self._set_attrs(kwargs)
        self._set_dict(kwargs)

    def _set_attrs(self, kwargs):
        for key, value in kwargs.items():
            setattr(self, key, value)

    def _set_dict(self, kwargs):
        self.update({'table_name': self.table_name})
        for key, value in kwargs.items():
            self.update({key: value})


class BaseSchema(Schema):
    pass


@dataclass
class BaseDataModel:
    __schema__ = BaseSchema

    @property
    def api(self):
        return self.__schema__().dump(self)

    @property
    def as_dict(self):
        return asdict(self)

    @property
    def schema(self):
        return self.__schema__

    @classmethod
    def api_many(cls, rows):
        return cls.__schema__().dump(rows, many=True)

    @property
    def binds(self):
        return asdict(self)

    @property
    def fields(self):
        return [item.name for item in fields(self)]

    @property
    def index(self):
        return [item.name for item in fields(self)]

    @property
    def payload(self):
        return self.__schema__().dump(self)

    @classmethod
    def payloads(cls, rows):
        return cls.__schema__().dump(rows, many=True)

    @classmethod
    def deserialise(cls, objs):
        return cls.__schema__().load(objs, many=True, unknown=EXCLUDE)


class BaseTable:
    __db_table__ = 'db_table'
    __db_schema__ = 'db_schema'
    __model__ = BaseDataModel
    __auto_generated_columns__ = []

    @property
    def db_table(self):
        return Identifier(self.__db_table__)

    @property
    def db_schema(self):
        return Identifier(self.__db_schema__)

    @property
    def db_fq_table(self):
        return Identifier(self.__db_schema__, self.__db_table__)

    @property
    def model(self):
        return self.__model__

    @property
    def _columns(self):
        return [
            item.name for item in fields(self.__model__)
        ]

    @property
    def columns(self):
        return [
            Identifier(column) for column in self._columns
            if column not in self.__auto_generated_columns__
        ]

    @property
    def all_columns(self):
        return [
            Identifier(column) for column in self._columns
        ]

    @property
    def fq_columns(self):
        return [
            Identifier(self.__db_table__, column) for column in self._columns
            if column not in self.__auto_generated_columns__
        ]

    @property
    def placeholders(self):
        return [
            Placeholder(name=column) for column in self._columns
            if column not in self.__auto_generated_columns__
        ]

    @property
    def anonymous_placeholders(self):
        return [
            Placeholder() for column in self._columns
            if column not in self.__auto_generated_columns__
        ]

    def _select_sql(self, where_fields, limit, order_by, order):
        table = self.db_fq_table

        select = SQL('SELECT * FROM {table}').format(table=table)
        where_clause = self._where(where_fields)
        order_clause = self._order_by(order_by, order)
        limit_clause = SQL('') if limit is None else SQL(
            'LIMIT {limit}').format(limit=Literal(limit))

        sql = SQL(' ').join([select, where_clause, order_clause, limit_clause])
        return sql

        sql = ('SELECT * FROM {table_name}{where_clause}{order_clause}'
               '{limit};')

        where_clause = self._where(where_fields)

        map = {
            'table_name': self.db_fq_table,
            'where_clause': where_clause,
            'order_clause': self._order_by(order_by, order),
            'limit': '' if limit is None else f' LIMIT {limit}'
        }
        return sql.format(**map)

    def select(self, binds=(), where_fields=[], limit=None, order_by=[],
               order=ASC):
        sql = self._select_sql(where_fields, limit, order_by, order)
        logger.debug(sql.as_string(db._connection()))
        result = db.query(sql, binds)
        return [self.model(**row) for row in result if isinstance(row, dict)]

    def _delete_sql(self, where_fields):
        table = self.db_fq_table

        delete = SQL('DELETE FROM {table}').format(table=table)
        where_clause = self._where(where_fields)

        sql = SQL(' ').join([delete, where_clause])
        return sql

        sql = 'DELETE FROM {table_name}{where_clause};'
        where_clause = self._where(where_fields)
        map = {
            'table_name': self.db_fq_table,
            'where_clause': where_clause
        }
        return sql.format(**map)

    def delete(self, binds, where_fields=[]):
        sql = self._delete_sql(where_fields)
        logger.debug(sql.as_string(db._connection()))
        result = db.delete(sql, binds)
        return [self.model(**row) for row in result if isinstance(row, dict)]

    def _update_sql(self, update_fields, where_fields):
        table = self.db_fq_table

        update = SQL('UPDATE {table}').format(table=table)
        update_clause = self._update_set(update_fields)
        where_clause = self._where(where_fields)
        returning = SQL(', ').join(self.all_columns)

        sql = SQL(' ').join([
            update, update_clause, where_clause,
            SQL('RETURNING'), returning])
        return sql

        sql = ('UPDATE {table_name}{update_clause}{where_clause} '
               'RETURNING {returning};')
        where_clause = self._where(where_fields)
        update_clause = self._update_set(update_fields)
        returning = ', '.join([
            f'"{column}"' for column in self.columns
        ])
        map = {
            'table_name': self.db_fq_table,
            'where_clause': where_clause,
            'update_clause': update_clause,
            'returning': returning
        }
        return sql.format(**map)

    def update(self, binds, update_fields=[], where_fields=[]):
        sql = self._update_sql(update_fields, where_fields)
        logger.debug(sql.as_string(db._connection()))
        result = db.update_with_return(sql, binds)
        return [self.model(**row) for row in result if isinstance(row, dict)]

    def _insert_sql(self):
        table = self.db_fq_table

        insert = SQL('INSERT INTO {table}').format(table=table)
        columns = SQL('').join([
            SQL('('),
            SQL(', ').join(self.columns),
            SQL(')')
        ])
        fields = SQL('').join([
            SQL('('),
            SQL(', ').join(self.placeholders),
            SQL(')')
        ])
        returning = SQL(', ').join(self.all_columns)

        sql = SQL(' ').join(
            [insert, columns, SQL('VALUES'), fields, SQL('RETURNING'),
             returning])
        return sql

        sql = ('INSERT INTO {table_name} ({columns}) VALUES ({fields}) '
               'RETURNING {returning};')
        columns = ', '.join([
            f'"{column}"' for column in self.columns
            if column not in self.__auto_generated_columns__
        ])
        fields = ', '.join([
            f'%({column})s' for column in self.columns
            if column not in self.__auto_generated_columns__
        ])
        returning = ', '.join([
            f'"{column}"' for column in self.columns
        ])
        map = {
            'table_name': self.db_fq_table,
            'columns': columns,
            'fields': fields,
            'returning': returning
        }
        return sql.format(**map)

    def insert(self, binds):
        sql = self._insert_sql()
        logger.debug(sql.as_string(db._connection()))
        result = db.insert_with_return(sql, binds)
        return [self.model(**row) for row in result]

    def _filter(self, fields, anonymous=False):
        filter_fields = self._filter_field_tuples(fields)

        return [
            SQL(' ').join([
                Identifier(name) if anonymous else
                Identifier(self.__db_table__, name),
                self._condition_selector(given_condition=condition)(name)
            ])
            for name, condition in sorted(filter_fields)
        ]

    def _where(self, fields):
        filtered_on = self._filter(fields)
        if len(filtered_on) > 0:
            filtered = SQL(' AND ').join(filtered_on)
            return SQL(' ').join([SQL('WHERE'), filtered])
            return ' WHERE ' + ' AND '.join(sorted(filtered_on))
        return SQL('')

    def _update_set(self, fields):
        filtered_on = self._filter(fields, anonymous=True)
        if len(filtered_on) > 0:
            filtered = SQL(', ').join(filtered_on)
            return SQL(' ').join([SQL('SET'), filtered])
            return ' SET ' + ', '.join(sorted(filtered_on))
        return SQL('')

    def api(self, rows):
        return self.model.api_many(rows)

    def payload(self, rows):
        return self.model.payloads(rows)

    def exists(self, binds, where_fields):
        rows = self.select(binds=binds, where_fields=where_fields)
        return len(rows) > 0

    def _order_by(self, fields, order):
        orders = {
            'ASC': SQL('ASC'),
            'DESC': SQL('DESC')
        }

        columns = SQL(', ').join(self.field_identifiers(fields))
        if len(fields) > 0:
            return SQL(' ').join([
                SQL('ORDER BY'),
                columns,
                orders.get(order.upper(), SQL('ASC'))
            ])
            return ' ORDER BY ' + columns + ' ' + order
        return SQL('')

    def _count_sql(self, group_fields, where_fields, limit, order_by, order):
        where_clause = self._where(where_fields)
        group_by = self._group_by(group_fields)
        group = self._group(group_fields)
        order_by_clause = self._order_by(order_by, order)
        limit_clause = SQL('') if limit is None else SQL(
            'LIMIT {limit}').format(limit=Literal(limit))

        sql = SQL(' ').join([
            SQL('SELECT'),
            group,
            SQL(',') if group != SQL('') else SQL(''),
            SQL('count(1) FROM {table}').format(table=self.db_fq_table),
            where_clause,
            group_by,
            order_by_clause,
            limit_clause
        ])
        return sql

    def count(self, group_fields=[], binds=(), where_fields=[], limit=None,
              order_by=[], order=ASC):
        sql = self._count_sql(group_fields, where_fields, limit, order_by,
                              order)
        logger.debug(sql.as_string(db._connection()))
        result = db.query(sql, binds)

        CountClass = make_dataclass(
            'CountClass', [('count', int), *group_fields])
        return [CountClass(**row) for row in result]

    def _group(self, fields):
        columns = self.field_identifiers(fields)
        if len(columns) > 0:
            return SQL(', ').join(columns)
        return SQL('')

    def _group_by(self, fields):
        columns = self.field_identifiers(fields)
        if len(columns) > 0:
            return SQL(' ').join([
                SQL('GROUP BY'),
                SQL(', ').join(columns)
            ])
        return SQL('')

    def deserialised(self, rows):
        return self.model.deserialise(rows)

    def binds(self, rows):
        return [obj.as_dict for obj in rows]

    def _insert_batch_sql(self, fields):
        table = self.db_fq_table

        insert = SQL('INSERT INTO {table}').format(table=table)
        columns = SQL('').join([
            SQL('('),
            SQL(', ').join(self.columns),
            SQL(')')
        ])
        fields = SQL('').join([
            SQL('('),
            SQL(', ').join(self.anonymous_placeholders),
            SQL(')')
        ])

        sql = SQL(' ').join([insert, columns, SQL('VALUES'), fields])
        return sql

        sql = ('INSERT INTO {table_name} ({columns}) VALUES ({fields})')
        columns = ', '.join([
            f'"{column}"' for column in fields
            if column not in self.__auto_generated_columns__
        ])
        fields = ', '.join([
            f'%s' for column in self.columns
            if column not in self.__auto_generated_columns__
        ])
        returning = ', '.join([
            f'"{column}"' for column in self.columns
        ])
        map = {
            'table_name': self.db_fq_table,
            'columns': columns,
            'fields': fields,
            'returning': returning
        }
        return sql.format(**map)

    def insert_batch(self, fields=[], data=()):
        sql = self._insert_batch_sql(fields)
        logger.debug(sql)
        result = db.execute_batch(sql, data)
        return result

    def _select_distinct_sql(self, distinct_fields, where_fields, limit, order_by, order):
        table = self.db_fq_table

        select = SQL('SELECT DISTINCT')
        distinct_clause = SQL(', ').join(
            self.field_identifiers(distinct_fields)
        )
        _from = SQL('FROM {table}').format(table=table)
        where_clause = self._where(where_fields)
        order_clause = self._order_by(order_by, order)
        limit_clause = SQL('') if limit is None else SQL(
            'LIMIT {limit}').format(limit=Literal(limit))

        sql = SQL(' ').join([
            select, distinct_clause, _from, where_clause, order_clause, limit_clause
        ])
        return sql

        sql = ('SELECT DISTINCT {distinct} FROM {table_name}{where_clause}{order_clause}'
               '{limit};')
        where_clause = self._where(where_fields)
        distinct = ', '.join([
            f'"{field}"' for field in distinct_fields
            if field in self.columns
        ])

        map = {
            'table_name': self.db_fq_table,
            'where_clause': where_clause,
            'order_clause': self._order_by(order_by, order),
            'limit': '' if limit is None else f' LIMIT {limit}',
            'distinct': distinct
        }
        return sql.format(**map)

    def select_distinct(self, binds=(), distinct_fields=[], where_fields=[], limit=None, order_by=[],
                        order=ASC):
        sql = self._select_distinct_sql(
            distinct_fields, where_fields, limit, order_by, order)
        logger.debug(sql)
        result = db.query(sql, binds)
        return result

    def field_identifiers(self, fields):
        return [
            Identifier(field) for field in fields
            if field in self._columns
        ]

    def _condition_selector(self, given_condition):
        CONDITIONS = {
            '=': self._equals,
            '!=': self._unequals,
            '&': self._bitwise_and,
            'in': self._in_list,
            'any': self._equals_any,
            'all': self._equals_all,
            '~': self._equals_regex,
            'like': self._like,
            '~~': self._like,
            'not any': self._unequals_any,
            'not all': self._unequals_all,
            'is': self._is,
            'is not': self._is_not
        }

        for condition, condition_fn in CONDITIONS.items():
            if condition == given_condition:
                return condition_fn

        return self._equals

    def _equals(self, field):
        return SQL(' ').join([SQL("="), Placeholder(name=field)])

    def _unequals(self, field):
        return SQL(' ').join([SQL("!="), Placeholder(name=field)])

    def _bitwise_and(self, field):
        return SQL(' ').join([
            SQL("&"),
            Placeholder(name=field),
            SQL("> 0")
        ])

    def _in_list(self, field):
        return SQL(' ').join([SQL("in"), Placeholder(name=field)])

    def _equals_any(self, field):
        return SQL('').join([
            SQL("= ANY("), Placeholder(name=field), SQL(")")])

    def _equals_all(self, field):
        return SQL('').join([
            SQL("= ALL("),
            Placeholder(name=field),
            SQL(")")
        ])

    def _equals_regex(self, field):
        return SQL(' ').join([SQL("~"), Placeholder(name=field)])

    def _like(self, field):
        return SQL(' ').join([SQL("~~"), Placeholder(name=field)])

    def _unequals_any(self, field):
        return SQL('').join([
            SQL("<> ANY("),
            Placeholder(name=field),
            SQL(")")
        ])

    def _unequals_all(self, field):
        return SQL('').join([
            SQL("<> ALL("),
            Placeholder(name=field),
            SQL(")")
        ])

    def _is(self, field):
        return SQL(' ').join([SQL("is"), Placeholder(name=field)])

    def _is_not(self, field):
        return SQL(' ').join([SQL("is not"), Placeholder(name=field)])

    def _filter_field_tuples(self, fields):
        filter_fields = []

        for field in fields:
            name, condition = (field.split(
                '::')) if '::' in field else ([field, ''])
            if name in self._columns:
                filter_fields.append((name, condition))

        return filter_fields
