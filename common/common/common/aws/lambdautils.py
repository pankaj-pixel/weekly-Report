import functools
import io
import json
import os
import re

import boto3
from common.logs import create_logging
from common.tasks.asynctask import FAILURE, PENDING, SUCCESS, async_task
from common.utils.validation import typed

SERVICE = 'common'
logger = create_logging(SERVICE)

s3_client = boto3.client('s3')


def status400(*args, **kwargs):
    return {
        'statusCode': 400,
        'body': 'Bad Request'
    }


def status403(*args, **kwargs):
    return {
        'statusCode': 403,
        'body': 'Forbidden'
    }


def status404(*args, **kwargs):
    return {
        'statusCode': 404,
        'body': 'Not Found'
    }


ROUTES = {}

BUCKETS = {}

EVENTS = {}

CORS_HEADERS = {
    'Access-Control-Allow-Headers': 'Authorization,content-type',
    'Access-Control-Allow-Origin': '*',
    'Access-Control-Allow-Methods': '*'
}

DEFAULT_HEADERS = {
    'Access-Control-Allow-Headers': 'Authorization,content-type',
    'Access-Control-Allow-Origin': '*',
    'Access-Control-Allow-Methods': '*'
}

UPLOAD_HEADERS = {
    'Access-Control-Allow-Headers': 'Authorization,content-type,upload-file',
    'Access-Control-Allow-Origin': '*',
    'Access-Control-Allow-Methods': '*'
}


def find_fn(key, routes):
    fn = routes.get(key, None)

    if fn is None:
        resource, method = key
        paths = [r[0] for r in routes if '\\' in r[0]]
        for path in paths:
            if re.match(path, resource):
                key = (path, method)

        fn = routes.get(key, status404)

    return fn


def route(routes=ROUTES):
    def _route(func):

        @functools.wraps(func)
        def wrapper_fn(*args, **kwargs):
            event, context = args
            method = event['httpMethod']
            resource = event['resource']
            key = (resource, method)
            fn = routes.get(key, status404)

            return func(*args, fn, **kwargs)

        return wrapper_fn
    return _route


def s3function(buckets=BUCKETS):
    def _bucket(func):

        @functools.wraps(func)
        def wrapper_fn(*args, **kwargs):
            event, context = args
            bucket = event['Records'][0]['s3']['bucket']['name']
            fn = buckets.get(bucket, status404)

            return func(*args, fn, **kwargs)

        return wrapper_fn
    return _bucket


def event_bridge(events=EVENTS):
    def _event_bridge(func):

        @functools.wraps(func)
        def wrapper_fn(*args, **kwargs):
            event, context = args
            type = event['eventBridge']['events'][0]['type']
            fn = events.get(type, status404)

            return func(*args, fn, **kwargs)

        return wrapper_fn
    return _event_bridge


def resource_id(event):
    path = event.get('path', -1)
    id = int(os.path.basename(path))
    return id


def resource_id_string(event):
    path = event.get('path', -1)
    id = os.path.basename(path)
    return id


class Task:
    def __init__(self, fn, name, service='common', endpoint='lambda',
                 completion_msg='Processing complete.', task_logger=logger):
        self.fn = fn
        self.name = name
        self.service = service
        self.endpoint = endpoint
        self.completion_msg = completion_msg
        self.logger = task_logger


def execute_task(event, context, task):
    task.logger.info(event)

    task_id = context.aws_request_id
    task_name = task.name

    task_data = {
        'service': task.service,
        'endpoint': task.endpoint,
        'user': 'system',
        'status': 'CREATED',
        'info': f'Accepted task {task_id}'
    }
    task_obj = async_task(task_id, task_data)
    task_obj.pre_run(task.logger, loghandlers=task.logger.handlers,
                     name=task_name)

    bucket = event['Records'][0]['s3']['bucket']['name']
    key = event['Records'][0]['s3']['object']['key']

    task.logger.info(f'Bucket={bucket}, Key={key}')

    file_obj = s3_client.get_object(Bucket=bucket, Key=key)
    file_as_bytes = io.BytesIO(file_obj['Body'].read())

    status_code = 201

    try:
        task_obj.update_status(PENDING)
        task_obj.update_info('Processing...')

        value = task.fn(file_as_bytes, key)

        result = SUCCESS
        task_obj.update_status(result)
    except Exception as error:
        status_code = 500
        value = f'Processing file {key} failed: {error}'
        task.logger.error(value)
        result = FAILURE
        task_obj.update_status(result)
    finally:
        task_obj.post_run(task.logger, result, value)
        task_obj.update_active(False)
        task_obj.update_info(value)

    task.logger.info(task.completion_msg)

    return {
        'statusCode': status_code,
        'body': json.dumps(value),
        'headers': CORS_HEADERS
    }


def success_200(body):
    return {
        'statusCode': 200,
        'body': json.dumps(body),
        'headers': CORS_HEADERS
    }


def success_201(body):
    return {
        'statusCode': 201,
        'body': json.dumps(body),
        'headers': CORS_HEADERS
    }


def success_202(body):
    return {
        'statusCode': 202,
        'body': json.dumps(body),
        'headers': CORS_HEADERS
    }


QUERY_ARG_NAMES = ['limit', 'order_by', 'order', 'where_fields', 'group_by']
QUERY_LIST_ARGS = ['order_by', 'where_fields', 'group_by']


def typed_query_args(params):
    return {
        key: [typed(val) for val in value.split(',')] if ',' in str(value) else
        [typed(value)] if key in QUERY_LIST_ARGS else value
        for key, value in params.items()
        if key in QUERY_ARG_NAMES
    }


def typed_query_binds(params, args={}):
    return {
        key: [typed(val) for val in value.split(',')] if ',' in str(value) else
        typed(value)
        for key, value in params.items()
        if key not in args
    }
