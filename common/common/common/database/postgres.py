"""Module for interacting with a postgres GNDT database.

"""
import logging
import os
from distutils.errors import LibError

import common.config as config
import common.utils.format as format
import psycopg2
import psycopg2.extras
from psycopg2.sql import SQL, Identifier, Literal

logger = logging.getLogger()


class PostgresDb:
    """A postgres database connection.

    A postgres database management object providing CRUD methods for data and
    tables.

    Methods:
        execute: execute SQL statement
        query: execute SQL query
        insert:
        insert_with_return:
        update:
        update_with_return:
        delete:
        truncate:
        clear_table:
        transaction:
        execute_script:
        execute_script_file:
        exceute_with_values:
        create_table:
    """

    def _connection(self):
        try:
            host = config.DB_ENDPOINT
            port = config.DB_PORT
            user = config.DB_USER
            password = config.DB_PASS
            connection = psycopg2.connect(
                host=host,
                port=port,
                database="postgres",
                user=user,
                password=password
            )
            return connection
        except psycopg2.OperationalError as error:
            raise error
        except (Exception, psycopg2.Error) as error:
            raise error
        return None

    def _cursor(self, commit: bool = False):
        connection = self._connection()

        if connection is None:
            raise Exception('No database connection...')

        cursor = connection.cursor(
            cursor_factory=psycopg2.extras.RealDictCursor
        )

        try:
            return cursor
        except psycopg2.DatabaseError as error:
            cursor.rollback()
            raise error
        else:
            if commit:
                cursor.commit()
        finally:
            cursor.close()
            # logger.debug("PostgreSQL cursor is closed")
            connection.close()
            # logger.debug("PostgreSQL connection is closed")

    def execute(self, sql, bindings=(), commit=True):
        """Execute an SQL statement.

        Executes an SQL statement on the database and returns rows returned.

        Args:
            sql (str): an SQL statement
            bindings (tuple): a tuple of bindings for the SQL statement
            commit (bool): commit flag

        Returns:
            list: rows return by the execution of the sql

        Raises:
            Exception: database connection fails
            psycopg2.ProgrammingError: sql cannot be executed successfully
            Exception: sql cannot be executed successfully and not a
                       psycopg2.ProgrammingError
        """
        result = []
        try:
            connection = self._connection()

            if connection is None:
                raise Exception('No database connection...')

            cur = connection.cursor(
                cursor_factory=psycopg2.extras.RealDictCursor
            )

            with cur as cursor:
                cursor.execute(sql, bindings)
                result = cursor.fetchall()
        except psycopg2.ProgrammingError as e:
            if 'no results to fetch' in str(e):
                result = []
                connection.commit()
                # logger.warning('No results to fetch.')
            else:
                result = str(e)
                raise psycopg2.ProgrammingError(e)
        except Exception as e:
            logger.error('Database execution failed: {}'.format(str(e)))
            result = False
        else:
            if commit:
                connection.commit()
        finally:
            cursor.close()
            # logger.debug("PostgreSQL cursor is closed")
            connection.close()
            # logger.debug("PostgreSQL connection is closed")
            return result

    def query(self, sql, bindings):
        """Execute a SELECT statement.

        Executes a SELECT statement on the database and returns any rows
        returned.

        Args:
            sql (str): an SQL statement
            bindings (tuple): a tuple of bindings for the SQL statement

        Returns:
            list: rows return by the execution of the sql
        """
        return self.execute(sql, bindings)

    def insert(self, sql, bindings):
        """Execute a INSERT statement.

        Executes a INSERT statement on the database and returns any rows
        returned.

        Args:
            sql (str): an SQL statement
            bindings (tuple): a tuple of bindings for the SQL statement

        Returns:
            list: rows return by the execution of the sql
        """
        return self.execute(sql, bindings)

    def insert_with_return(self, sql, bindings):
        """Execute a INSERT statement.

        Executes a INSERT statement on the database and returns any rows
        returned.

        Args:
            sql (str): an SQL statement
            bindings (tuple): a tuple of bindings for the SQL statement

        Returns:
            list: rows return by the execution of the sql
        """
        return self.execute(sql, bindings)

    def update(self, sql, bindings):
        """Execute a UPDATE statement.

        Executes a UPDATE statement on the database and returns any rows
        returned.

        Args:
            sql (str): an SQL statement
            bindings (tuple): a tuple of bindings for the SQL statement

        Returns:
            list: rows return by the execution of the sql
        """
        return self.execute(sql, bindings)

    def update_with_return(self, sql, bindings):
        """Execute a UPDATE statement.

        Executes a UPDATE statement on the database and returns any rows
        returned.

        Args:
            sql (str): an SQL statement
            bindings (tuple): a tuple of bindings for the SQL statement

        Returns:
            list: rows return by the execution of the sql
        """
        return self.execute(sql, bindings)

    def delete(self, sql, bindings):
        """Execute a DELETE statement.

        Executes a DELETE statement on the database and returns any rows
        returned.

        Args:
            sql (str): an SQL statement
            bindings (tuple): a tuple of bindings for the SQL statement

        Returns:
            list: rows return by the execution of the sql
        """
        return self.execute(sql, bindings)

    def truncate(self, table, schema):
        """Truncates a database table.

        Executes TRUNCATE on the database table provided.

        Args:
            table (str): fully qualified table name, e.g. schema.table_name

        Returns:
            list: rows return by the execution of the sql
        """
        statement = SQL('TRUNCATE TABLE {schema}.{table}').format(
            table=Identifier(table), schema=Identifier(schema)
        )
        return self.execute(statement, ())

    def clear_table(self, table):
        """Deletes all rows from a database table.

        Executes DELETE with no condition on the database table provided.

        Args:
            table (str): fully qualified table name, e.g. schema.table_name

        Returns:
            list: rows return by the execution of the sql
        """
        return self.delete('DELETE FROM {}'.format(table), ())

    def transaction(self, sqls=[], commit=True):
        """Executes multiple statements in a single transaction.

        Executes multiple sql statements in a single transaction.

        Args:
            sqls (list): sql statements
            commit (bool): commit flag

        Returns:
            list: rows return by the execution of the sql
        """
        result = []
        try:
            connection = self._connection()

            if connection is None:
                raise Exception('No database connection...')

            cur = connection.cursor(
                cursor_factory=psycopg2.extras.RealDictCursor
            )

            with cur as cursor:
                for sql in sqls:
                    _sql, _binds = sql
                    cursor.execute(_sql, _binds)
                result = cursor.fetchall()
        except psycopg2.ProgrammingError as e:
            if 'no results to fetch' in str(e):
                result = []
                connection.commit()
            else:
                raise psycopg2.ProgrammingError(e)
        except Exception as e:
            logger.error('Database execution failed: {}'.format(str(e)))
            return False
        else:
            if commit:
                connection.commit()
        finally:
            cursor.close()
            # logger.debug("PostgreSQL cursor is closed")
            connection.close()
            # logger.debug("PostgreSQL connection is closed")
            return result

        '''try:
            with self._cursor() as cursor:
                for sql in sqls:
                    self.execute(sql[0], sql[1])
                    yield cursor.fetchall()
        except psycopg2.ProgrammingError as e:
            if 'no results to fetch' in str(e):
                yield []
            else:
                raise psycopg2.ProgrammingError(e)
        except Exception as e:
            logger.error('Database execution failed: {}'.format(str(e)))
            return False'''

    def execute_script(self, script):
        """Executes an sql script.

        Executes multiple sql statements as an sql script.

        Args:
            script (str): sql script

        Returns:
            list: rows return by the execution of the sql
        """
        try:
            with self._cursor() as cursor:
                return cursor.execute(script)
        except psycopg2.ProgrammingError as e:
            if 'no results to fetch' in str(e):
                yield []
            else:
                raise psycopg2.ProgrammingError(e)
        except Exception as e:
            logger.error('Database execution failed: {}'.format(str(e)))
            return False

    def execute_script_file(self, file):
        """Executes an sql script from a file.

        Executes multiple sql statements as an sql script from a file input.

        Args:
            file (str): full file name
        """
        if os.path.isfile(file):
            with open(file) as script_file:
                script = script_file.read()
                self.execute_script(script)

    def execute_with_values(self, sql, values, template=None):
        """Executes sql with multiple VALUES items.

        Executes sql with multiple VALUES items. e.g.

        INSERT INTO my_table (a, b, c) VALUES (0, 1, 2), (10, 11, 12)

        Args:
            sql (str): sql statement with single placeholder for values list
            values (list): a list of tuple to be used as the values list
                           e.g. [(0, 1, 2), (10, 11, 12)]

        Returns:
            bool: success of the execution
        """
        connection = self._connection()

        if connection is None:
            raise Exception('No database connection...')

        cursor = connection.cursor(
            cursor_factory=psycopg2.extras.RealDictCursor
        )

        if template is not None:
            kwargs = {
                'template': template
            }
        else:
            kwargs = {}

        results = []
        try:
            results = psycopg2.extras.execute_values(
                cursor, sql, values, fetch=True, **kwargs)
            connection.commit()
        except Exception as e:
            logger.warning('Execute with values failed: {}'.format(e))
            return False
        finally:
            cursor.close()
            # logger.debug("PostgreSQL cursor is closed")
            connection.close()
            # logger.debug("PostgreSQL connection is closed")
            return results

    def create_table(self, tablename, field_definitions, schema=None, constraints=[]):
        """Creates a database table.

        Creates a database table into the database.

        Args:
            tablename (str): name of the table
            field_definitions (list): list of field defintions for the table
                 [
                    {
                        'name': 'column1',
                        'type': 'TEXT',
                        'constraints': [
                            'NOT NULL DEFAULT '0''
                        ]
                    }
                ]
            schema (str): schema where the table is to be created
            constraints (list): list of constraints on the table
                [
                    {
                        'id': 'table_pkey',
                        'type': 'PRIMARY KEY',
                        'refs': ['id']
                    }
                ]
        """

        schema = schema if schema is not None else ''

        column_defs = SQL(',').join(self._field_definitions(field_definitions))
        constraint_defs = SQL(',').join(self._constraints(constraints))
        declaration = 'CREATE TABLE IF NOT EXISTS {schema}.{table_name} ' \
            '({columns}'
        termination = SQL(');')

        statement = SQL(', ').join([
            SQL(declaration).format(
                schema=Identifier(schema),
                table_name=Identifier(tablename),
                columns=column_defs
            ),
            SQL('{constraints}').format(constraints=constraint_defs)
        ])

        statement = SQL('').join([statement, termination])

        logger.debug(statement.as_string(self._connection()))

        try:
            result = self.execute(statement)
            result = f'Created table: {tablename}.' if result == [] else result
            logger.info(result)
        except Exception as e:
            result = str(e)
            logger.error(f'Could not create table: {result}')

        return result

    def _field_definitions(self, field_definitions):
        fields = []

        for field in field_definitions:
            snippets = [SQL(item) for item in field['constraints']]
            constraints = SQL(' ').join(snippets)
            statement = SQL('''{name} {type} {constraints}''').format(
                name=Identifier(field['name']),
                type=SQL(field['type']),
                constraints=constraints
            )
            fields.append(statement)

        return fields

    def _constraints(self, constraints):
        constrnts = []

        for constraint in constraints:
            _type = SQL(constraint['type'])
            id = Identifier(constraint['id'])

            ref_snippets = [
                SQL('{ref}').format(ref=Identifier(item))
                for item in constraint['refs']
            ]

            refs = SQL('({refs})').format(refs=SQL(', ').join(ref_snippets)
                                          )

            statement = SQL('CONSTRAINT {id} {type} {refs}').format(
                type=_type,
                id=id,
                refs=refs
            )
            constrnts.append(statement)

        return constrnts

    def add_column(self, tablename, columnname):
        sql = 'ALTER TABLE cmbulk.\"{}\" ADD COLUMN \"{}\" text'.format(
            tablename,
            columnname
        )
        return db.execute(sql, ())

    def drop_column(self, tablename, columnname):
        sql = 'ALTER TABLE cmbulk.\"{}\" DROP COLUMN \"{}\"'.format(
            tablename,
            columnname)
        return db.execute(sql, ())

    def execute_batch(self, sql, tuples):
        connection = self._connection()

        if connection is None:
            raise Exception('No database connection...')

        cursor = connection.cursor(
            cursor_factory=psycopg2.extras.RealDictCursor
        )

        results = []
        try:
            results = psycopg2.extras.execute_batch(
                cursor, sql, tuples, page_size=10000)
            connection.commit()
            results = ['Batched execution complete.']
        except Exception as e:
            logger.warning('Execute batch failed: {}'.format(e))
            results = False
        finally:
            cursor.close()
            # logger.debug("PostgreSQL cursor is closed")
            connection.close()
            # logger.debug("PostgreSQL connection is closed")
            return results


db = PostgresDb()


def postgres_connection():
    """Postgres database connection object.

    A helper function to provide a postgres database connection object that may
    be needed by other modules for connecting to the database, e.g. Pandas.

    Returns:
        psycopg2.connect: database connection object
    """
    db = PostgresDb()
    return db._connection()


def table_columns(tablename, schema):
    return db.query(
        '''SELECT *
FROM information_schema.columns
WHERE table_schema = %s
AND table_name = %s;''',
        (schema, tablename)
    )
