import logging
from dataclasses import dataclass
from datetime import datetime

from common.database import db
from common.database.model import BaseDataModel, BaseTable
from marshmallow import Schema, fields
from psycopg2.sql import SQL, Identifier, Literal

logger = logging.getLogger()


'''
################################################################################
stats.eri_throughput table
################################################################################
'''


class EricssonThroughputSchema(Schema):

    site = fields.Int()
    operator = fields.Int()
    technology = fields.Str()
    port = fields.Str()
    kpi = fields.Str()
    timestamp = fields.DateTime()
    throughput = fields.Float()


@ dataclass
class EricssonThroughputModel(BaseDataModel):
    __schema__ = EricssonThroughputSchema

    site: int
    operator: int
    technology: str
    port: str
    kpi: str
    timestamp: datetime
    throughput: float


class EricssonThroughputTable(BaseTable):
    __db_table__ = 'eri_throughput'
    __db_schema__ = 'stats'
    __model__ = EricssonThroughputModel


'''
################################################################################
stats.eri_throughput_peak view
################################################################################
'''


class EricssonThroughputPeakSchema(Schema):

    site = fields.Int()
    operator = fields.Int()
    technology = fields.Str()
    port = fields.Str()
    kpi = fields.Str()
    timestamp = fields.DateTime()
    peak = fields.Float()


@ dataclass
class EricssonThroughputPeakModel(BaseDataModel):
    __schema__ = EricssonThroughputPeakSchema

    site: int
    operator: int
    technology: str
    port: str
    kpi: str
    timestamp: datetime
    peak: float


class EricssonThroughputPeakTable(BaseTable):
    __db_table__ = 'eri_throughput_peak'
    __db_schema__ = 'stats'
    __model__ = EricssonThroughputPeakModel


'''
################################################################################
stats.eri_throughput_total view
################################################################################
'''


class EricssonThroughputTotalAtTimeSchema(Schema):

    site = fields.Int()
    operator = fields.Int()
    technology = fields.Str()
    port = fields.Str()
    kpi = fields.Str()
    timestamp = fields.DateTime()
    throughput = fields.Float()
    total = fields.Float()


@ dataclass
class EricssonThroughputTotalAtTimeModel(BaseDataModel):
    __schema__ = EricssonThroughputTotalAtTimeSchema

    site: int
    operator: int
    technology: str
    port: str
    kpi: str
    timestamp: datetime
    throughput: float
    total: float


class EricssonThroughputTotalAtTimeView(BaseTable):
    __db_table__ = 'eri_throughput'
    __db_schema__ = 'stats'
    __model__ = EricssonThroughputTotalAtTimeModel

    KEY_FIELDS = ['site', 'operator', 'technology', 'port', 'timestamp']

    def _select_sql(self, where_fields, limit, order_by, order, index=None):
        table = self.db_fq_table

        logger.debug(f'index is {index}')

        select = SQL('SELECT * FROM {table}').format(table=table)
        where_clause = self._where(where_fields, index)
        order_clause = self._order_by(order_by, order)
        limit_clause = SQL('') if limit is None else SQL(
            'LIMIT {limit}').format(limit=Literal(limit))

        sql = SQL(' ').join([select, where_clause, order_clause, limit_clause])
        return sql

    def _where(self, fields, index=None):
        logger.debug(f'where field index is {index}')
        filtered_on = self._filter(fields, False, index)
        if len(filtered_on) > 0:
            filtered = SQL(' AND ').join(filtered_on)
            return SQL(' ').join([SQL('WHERE'), filtered])
            return ' WHERE ' + ' AND '.join(sorted(filtered_on))
        return SQL('')

    def _filter(self, fields, anonymous=False, index=None):
        filter_fields = self._filter_field_tuples(fields)

        logger.debug(f'placeholder index is {index}')

        if index is not None:
            return [
                SQL(' ').join([
                    Identifier(name) if anonymous else
                    Identifier(self.__db_table__, name),
                    self._condition_selector(
                        given_condition=condition)(f'{name}_{index}')
                ])
                for name, condition in sorted(filter_fields)
            ]

        return [
            SQL(' ').join([
                Identifier(name) if anonymous else
                Identifier(self.__db_table__, name),
                self._condition_selector(given_condition=condition)(name)
            ])
            for name, condition in sorted(filter_fields)
        ]

    def union(self, subsets=[]):
        limit = None
        order_by = []
        order = 'DESC'

        sqls = [
            self._select_sql(self.KEY_FIELDS, limit, order_by, order, index)
            for index, subset in enumerate(subsets)
        ]

        binds = {
            f'{key}_{index}': value
            for index, subset in enumerate(subsets)
            for key, value in subset.items()
        }

        logger.debug(binds)

        unioned = SQL(' UNION ').join(sqls)

        select = SQL(
            'SELECT *, sum(totals.throughput) over () as total FROM ({unioned}) totals'
        ).format(unioned=unioned)
        logger.debug(select.as_string(db._connection()))
        result = db.query(select, binds)
        return [self.model(**row) for row in result if isinstance(row, dict)]
