import json
from collections import namedtuple
from dataclasses import dataclass
from datetime import datetime

from common.database import db
from common.database.model import BaseDataModel, BaseTable
from marshmallow import Schema, fields

SUCCESS = "SUCCESS"
FAILURE = "FAILURE"
PENDING = "PENDING"
INITIALISED = "INITIALISED"

field_names = [
    'id',
    'service',
    'endpoint',
    'user',
    'status',
    'info',
    'callback_url',
    'output_url',
    'logs_url',
    'active',
    'created',
    'last_modified'
]
AsyncTaskRow = namedtuple('AsyncTaskRow', field_names)


class AsyncTaskSchema(Schema):
    id = fields.Str()
    service = fields.Str()
    endpoint = fields.Str()
    user = fields.Str()
    status = fields.Str()
    info = fields.Str(allow_none=True)
    callback_url = fields.Str(data_key='callbackUrl', allow_none=True)
    output_url = fields.Str(data_key='outputUrl', allow_none=True)
    logs_url = fields.Str(data_key='logsUrl', allow_none=True)
    active = fields.Boolean()
    created = fields.DateTime()
    last_modified = fields.DateTime(data_key='lastModified')


@dataclass
class AsyncTaskModel(BaseDataModel):
    __schema__ = AsyncTaskSchema

    id: str
    service: str = ''
    endpoint: str = ''
    user: str = ''
    status: str = INITIALISED
    info: str = None
    callback_url: str = None
    output_url: str = None
    logs_url: str = None
    active: bool = True
    created: datetime = None
    last_modified: datetime = None


class AsyncTaskTable(BaseTable):
    __db_table__ = 'async_task'
    __db_schema__ = 'toolkit'
    __model__ = AsyncTaskModel


class AsyncTask2:
    """An asynchronous task executed in the backend.
    """

    TABLE = AsyncTaskTable()

    @property
    def as_dict(self):
        return self.async_task.as_dict

    @property
    def id(self):
        return self.async_task.id

    @property
    def payload(self):
        data = self.async_task.api
        return json.dumps(data)

    @property
    def status(self):
        return self.async_task.status

    def __init__(self, data):
        row = self.query(data)
        if len(row) == 1:
            self.async_task = row.pop()
        elif len(row) == 0:
            async_task = AsyncTaskModel(**data)
            self.insert(async_task.as_dict)
            row = self.query(data)
            self.async_task = row.pop()
        else:
            self.async_task = None

    def _refresh(self):
        """Updates the object's data from the database
        """
        row = self.query(self.as_dict)
        self.async_task = row.pop()
        return True

    def query(self, data):
        """Returns @dataclass of row data.

        Returns:
            list: list of @dataclass
        """
        result = self.TABLE.select(data, ['id'])
        return result

    def insert(self, data):
        """Returns namedtuple of row data.

        Returns:
            list: list of namedtuple
        """
        now = datetime.now()
        data.update({
            'created': now,
            'last_modified': now
        })
        result = self.TABLE.insert(data)
        return result

    @classmethod
    def delete(cls, id):
        """Returns status of database delete execution.

        Returns:
            bool: status of the execution
        """
        binds = {
            'id': id
        }
        cls.TABLE.delete(binds, ['id'])
        return True

    def update(self, field, value):
        """Returns result of database update execution.

        Returns:
            list: result of the execution
        """
        now = datetime.now()
        data = {
            **self.as_dict,
            field: value,
            'last_modified': now
        }
        result = self.TABLE.update(data, [field, 'last_modified'], ['id'])
        self._refresh()
        return result

    def update_status(self, status):
        return self.update('status', status)

    def update_info(self, info):
        return self.update('info', info)

    def update_callback_url(self, callback_url):
        return self.update('callback_url', callback_url)

    def update_output_url(self, output_url):
        return self.update('output_url', output_url)

    def update_logs_url(self, logs_url):
        return self.update('logs_url', logs_url)

    def update_active(self, active):
        return self.update('active', active)

    def pre_run(self, logger, loghandlers=(), name='Async Task'):
        """Initiates logging for the async task

        Returns:
            None
        """
        task = {
            'name': name,
            'id': self.id
        }

        for handler in loghandlers:
            handler.task(task)

        logger.info('Initiating task {}'.format(self.id))

    def post_run(self, logger, result, value):
        """Finalises logging for the async task

        Returns:
            None
        """
        logger.info(
            'Finalising task {} : {}, {}'.format(
                self.id, result, value
            )
        )


class AsyncTask:
    """An asynchronous task executed in the backend.
    """

    def __init__(
        self,
        id,
        service='',
        endpoint='',
        user='',
        status=INITIALISED,
        info=None,
        callback_url=None,
        output_url=None,
        logs_url=None,
        active=True,
        created=None,
        last_modified=None
    ):
        self.id = id
        self.service = service
        self.endpoint = endpoint
        self.user = user
        self.status = status
        self.info = info
        self.callback_url = callback_url
        self.output_url = output_url
        self.logs_url = logs_url
        self.active = active
        self.created = created
        self.last_modified = last_modified
        row = self.query()
        if len(row) > 0:
            self._refresh()
        else:
            self.insert()
            self._refresh()

    def _refresh(self):
        """Updates the object's data from the database
        """
        data = self.query()
        result = self._update(data)
        return result

    def _row(self, row_dict):
        """Returns a database row data as a named tuple.

        Args:
            row_dict (dict): the database data for a row
        Returns:
            namedtuple: row data
        """
        row = AsyncTaskRow(
            row_dict['id'],
            row_dict['service'],
            row_dict['endpoint'],
            row_dict['user'],
            row_dict['status'],
            row_dict['info'],
            row_dict['callback_url'],
            row_dict['output_url'],
            row_dict['logs_url'],
            row_dict['active'],
            row_dict['created'],
            row_dict['last_modified']
        )
        return row

    def _update(self, result):
        """Updates the object's attributes.

        Args:
            result (list): list of database row data
        Returns:
            bool: updated (True) or emptied (False)
        """
        if len(result) > 0:
            row = result.pop()
            self.id = row.id
            self.service = row.service
            self.endpoint = row.endpoint
            self.user = row.user
            self.status = row.status
            self.info = row.info
            self.callback_url = row.callback_url
            self.output_url = row.output_url
            self.logs_url = row.logs_url
            self.active = row.active
            self.created = row.created
            self.last_modified = row.last_modified
            return True
        else:
            self.id = None
            self.service = None
            self.endpoint = None
            self.user = None
            self.status = None
            self.info = None
            self.callback_url = None
            self.output_url = None
            self.logs_url = None
            self.active = None
            self.created = None
            self.last_modified = None
            return False

    def _as_dict(self):
        """Returns the object attributes as a dictionary.

        Returns:
            dict: object attributes
        """
        return {
            'id': self.id,
            'service': self.service,
            'endpoint': self.endpoint,
            'user': self.user,
            'status': self.status,
            'info': self.info,
            'callback_url': self.callback_url,
            'output_url': self.output_url,
            'logs_url': self.logs_url,
            'active': self.active,
            'created': self.created,
            'last_modified': self.last_modified
        }

    def query(self):
        """Returns namedtuple of row data.

        Returns:
            list: list of namedtuple
        """
        sql = 'SELECT * FROM toolkit.async_task where id = %s'
        binds = (self.id, )
        result = db.query(sql, binds)
        return [self._row(row) for row in result]

    def insert(self):
        """Returns namedtuple of row data.

        Returns:
            list: list of namedtuple
        """
        sql = '''INSERT INTO toolkit.async_task (id, service, endpoint, "user",
                    status, info, callback_url, output_url, logs_url, active,
                    created, last_modified)
                 VALUES ( %(id)s, %(service)s, %(endpoint)s, %(user)s,
                         %(status)s, %(info)s, %(callback_url)s,
                         %(output_url)s, %(logs_url)s, %(active)s,
                         now(), now() )'''
        binds = self._as_dict()
        result = db.insert(sql, binds)
        return [self._row(row) for row in result]

    @staticmethod
    def delete(id):
        """Returns status of database delete execution.

        Returns:
            bool: status of the execution
        """
        sql = 'DELETE FROM toolkit.async_task where id = %s'
        binds = (id, )
        db.delete(sql, binds)
        return True

    def update_status(self, status):
        """Returns status of database update execution.

        Returns:
            bool: status of the execution
        """
        sql = '''UPDATE toolkit.async_task
              SET status = %s, last_modified = now() where id = %s'''
        binds = (status, self.id)
        db.update(sql, binds)
        self._refresh()
        return True

    def update_info(self, info):
        """Returns status of database update execution.

        Returns:
            bool: status of the execution
        """
        sql = '''UPDATE toolkit.async_task
              SET info = %s, last_modified = now() where id = %s'''
        binds = (info, self.id)
        db.update(sql, binds)
        self._refresh()
        return True

    def update_callback_url(self, callback_url):
        """Returns status of database update execution.

        Returns:
            bool: status of the execution
        """
        sql = '''UPDATE toolkit.async_task
              SET callback_url = %s, last_modified = now() where id = %s'''
        binds = (callback_url, self.id)
        db.update(sql, binds)
        self._refresh()
        return True

    def update_output_url(self, output_url):
        """Returns status of database update execution.

        Returns:
            bool: status of the execution
        """
        sql = '''UPDATE toolkit.async_task
              SET output_url = %s, last_modified = now() where id = %s'''
        binds = (output_url, self.id)
        db.update(sql, binds)
        self._refresh()
        return True

    def update_logs_url(self, logs_url):
        """Returns status of database update execution.

        Returns:
            bool: status of the execution
        """
        sql = '''UPDATE toolkit.async_task
              SET logs_url = %s, last_modified = now() where id = %s'''
        binds = (logs_url, self.id)
        db.update(sql, binds)
        self._refresh()
        return True

    def update_active(self, active):
        """Returns status of database update execution.

        Returns:
            bool: status of the execution
        """
        sql = '''UPDATE toolkit.async_task
              SET active = %s, last_modified = now() where id = %s'''
        binds = (active, self.id)
        db.update(sql, binds)
        self._refresh()
        return True

    def pre_run(self, logger, loghandlers=(), name='Async Task'):
        """Initiates logging for the async task

        Returns:
            None
        """
        task = {
            'name': name,
            'id': self.id
        }

        for handler in loghandlers:
            handler.task(task)

        logger.info('Initiating task {}'.format(self.id))

    def post_run(self, logger, result, value):
        """Finalises logging for the async task

        Returns:
            None
        """
        logger.info(
            'Finalising task {} : {}, {}'.format(
                self.id, result, value
            )
        )


def async_task(id, kwargs={}):
    data = {'id': id, **kwargs}
    return AsyncTask2(data)
