import logging

from common.database import db


class Log(logging.Handler):
    def task(self, task):
        self._task = task

    def emit(self, record):
        log = {
            'args': str(record.__dict__['args']),
            'created': record.__dict__['created'],
            'exc_info': record.__dict__['exc_info'],
            'filename': record.__dict__['filename'],
            'funcname': record.__dict__['funcName'],
            'levelname': record.__dict__['levelname'],
            'levelno': record.__dict__['levelno'],
            'lineno': record.__dict__['lineno'],
            'module': record.__dict__['module'],
            'msecs': record.__dict__['msecs'],
            'msg': record.__dict__['msg'],
            'name': record.__dict__['name'],
            'pathname': record.__dict__['pathname'],
            'process': record.__dict__['process'],
            'processname': record.__dict__['processName'],
            'relativecreated': record.__dict__['relativeCreated'],
            'stack_info': record.__dict__['stack_info'],
            'thread': record.__dict__['thread'],
            'threadname': record.__dict__['threadName'],
            'task_id': self._task.get('id', '??'),
            'task_name': self._task.get('name', '??')
        }

        sql = '''INSERT INTO toolkit.log(
            args,
            created,
            exc_info,
            filename,
            funcname,
            levelname,
            levelno,
            lineno,
            module,
            msecs,
            msg,
            name,
            pathname,
            process,
            processname,
            relativecreated,
            stack_info,
            thread,
            threadname,
            task_id,
            task_name
        ) VALUES (
            %(args)s,
            to_timestamp(%(created)s),
            %(exc_info)s,
            %(filename)s,
            %(funcname)s,
            %(levelname)s,
            %(levelno)s,
            %(lineno)s,
            %(module)s,
            %(msecs)s,
            %(msg)s,
            %(name)s,
            %(pathname)s,
            %(process)s,
            %(processname)s,
            %(relativecreated)s,
            %(stack_info)s,
            %(thread)s,
            %(threadname)s,
            %(task_id)s,
            %(task_name)s
        )'''
        db.insert(sql, log)


def create_logging(name):
    hdlr = Log()
    hdlr.task({'id': '??', 'name': '??'})
    log = logging.getLogger(name)
    log.addHandler(hdlr)
    log.setLevel(10)

    return log


def record_factory(*args, **kwargs):
    record = old_factory(*args, **kwargs)
    record.task_id = '-'
    record.task_name = '-'
    return record


old_factory = logging.getLogRecordFactory()
logging.setLogRecordFactory(record_factory)

logging.basicConfig(
    level=logging.INFO
)
