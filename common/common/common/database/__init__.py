"""Module for interaction with GNDT database.

"""

import common.config as config
from common.database.postgres import db
from playhouse.postgres_ext import PostgresqlExtDatabase

postgres_config = {
    'host': config.DB_ENDPOINT,
    'port': config.DB_PORT,
    'user': config.DB_USER,
    'password': config.DB_PASS
}


peewee_db = PostgresqlExtDatabase(
    'postgres', autoconnect=True, **postgres_config)
