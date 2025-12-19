import json

import boto3
import common.config as config
from common.aws.lambdautils import status400, DEFAULT_HEADERS
from common.tasks.asynctask import AsyncTaskSchema, async_task

lambda_client = boto3.client('lambda')

HOSTED_ZONE = config.AWS_HOSTED_ZONE
CORE_API = f'core.api.{HOSTED_ZONE}'


class AsyncFn:
    def __init__(self, service, fn_name, logger):
        self.service = service
        self.fn_name = fn_name
        self.logger = logger

    def update_log_handler(self, task_id, name='Async Task'):
        """Updates the log hander with the current task id.

        Args:
            task_id (str): the current task id
        Returns:
            bool: success of the update
        """
        for handler in self.logger.handlers:
            handler.task({
                'name': name,
                'id': task_id
            })
        return True

    def host(self):
        pass

    def response_data(self, task_obj):
        return task_obj.payload
        schema = AsyncTaskSchema()
        response = schema.dumps(task_obj)
        self.logger.info(f'response={response}')
        return response

    def user(self, event):
        """Returns the user who requested the report.

        Args:
            event (dict): the event sent to Lambda
        Returns:
            str: user id (email address)
        """
        request_context = event.get('requestContext', {})
        authorizer = request_context.get('authorizer', {})
        claims = authorizer.get('claims', {})
        email = claims.get('email', None)

        return email

    def roles(self, event):
        """Returns the user roles of the user who requested the report.

        Args:
            event (dict): the event sent to Lambda
        Returns:
            list: user roles
        """
        request_context = event.get('requestContext', {})
        authorizer = request_context.get('authorizer', {})
        claims = authorizer.get('claims', {})
        roles = claims.get('cognito:groups', '')
        roles = roles.split(',')

        return roles

    def async_invoke(self, event, context):
        """Returns the http response for the async invocation.

        Args:
            event (dict): the event sent to Lambda
            context (obj):
        Returns:
            dict: http response
        """
        self.logger.debug(event)
        self.logger.debug(context)

        payload = json.dumps(event).encode()
        host = event.get('headers', {}).get('Host', None)

        if host is None:
            return status400()

        response = lambda_client.invoke(
            FunctionName=self.fn_name,
            InvocationType='Event',
            Payload=payload
        )

        response_meta = response['ResponseMetadata']
        status_code = response['StatusCode']
        task_id = response_meta['RequestId']
        self.update_log_handler(task_id)

        task_data = {
            'service': self.service,
            'endpoint': event['path'],
            'user': self.user(event),
            'status': 'CREATED',
            'info': f'Accepted task {task_id}',
            'callback_url': f'https://{CORE_API}/async_tasks/{task_id}',
            'logs_url': f'https://{CORE_API}/task_logs/{task_id}'
        }

        task_obj = async_task(task_id, task_data)
        async_response = self.response_data(task_obj)

        return {
            'statusCode': status_code,
            'body': async_response,
            'headers': DEFAULT_HEADERS
        }
