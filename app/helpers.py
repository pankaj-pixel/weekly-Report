import pandas as pd
import petl as etl
from common.database.postgres import postgres_connection


def pandas_dataframe_from_sql(sql, binds=()):
    return pd.read_sql(sql, postgres_connection(), params=binds)


def etl_from_dataframe(df):
    return etl.fromdataframe(df)


def etl_cat(tables):
    return etl.cat(*tables)


def etl_to_db(table, table_name, schema=None):
    etl.todb(table, postgres_connection(), table_name, schema=schema)


def etl_cut(fields):
    return etl.cut(*fields)


def etl_from_dicts(dicts):
    header = dicts[0].keys()
    table = etl.fromdicts(dicts, header=header)
    return table
