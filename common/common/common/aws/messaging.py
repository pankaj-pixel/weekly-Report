from datetime import datetime
from time import sleep

import boto3
import common.config as config

try:
    from factory import op_log as logger
except Exception:
    import logging
    logger = logging.getLogger('app')

BASE_URL = f'https://sqs.eu-west-2.amazonaws.com/{config.AWS_ACCOUNT_ID}'
REPORT_REQ_Q = f'{BASE_URL}/gndt-report-request.fifo'
REPORT_RESP_Q = f'{BASE_URL}/gndt-report-response.fifo'
AUDIT_REQ_Q = f'{BASE_URL}/gndt-audit-request.fifo'
AUDIT_RESP_Q = f'{BASE_URL}/gndt-audit-response.fifo'


def get_request_id(source):
    return f'{source}-{datetime.now().timestamp()}'


class SQS:
    SQS_CLIENT = boto3.client(
        'sqs', endpoint_url='https://sqs.eu-west-2.amazonaws.com/',
        region_name='eu-west-2')

    @classmethod
    def send_message(cls, queue, body='', attributes={}, source='backend'):
        request_id = get_request_id(source)
        attributes.update({
            'request_id': {
                'StringValue': request_id,
                'DataType': 'String'
            },
            'source': {
                'StringValue': source,
                'DataType': 'String'
            }
        })

        response = cls.SQS_CLIENT.send_message(
            QueueUrl=queue,
            MessageBody=body,
            MessageAttributes=attributes,
            MessageDeduplicationId=request_id,
            MessageGroupId=source
        )

        return request_id, response

    @classmethod
    def send_request(cls, queue, body='', attributes={}, source='backend'):
        logger.debug(
            'Sending request with body={}, attributes={}, source={}'.format(
                body, attributes, source
            )
        )
        request_id, response = cls.send_message(
            queue, body=body, attributes=attributes, source=source)
        return request_id, response

    @classmethod
    def send_response(cls, queue, request_id, body='-', attributes={},
                      source='backend'):
        logger.debug(
            'Sending response with request_id={}, body={}, attributes={},'
            'source={}'.format(
                request_id, body, attributes, source
            )
        )
        attributes.update({
            'request_id': {
                'StringValue': request_id,
                'DataType': 'String'
            },
            'source': {
                'StringValue': source,
                'DataType': 'String'
            }
        })

        response = cls.SQS_CLIENT.send_message(
            QueueUrl=queue,
            MessageBody=body,
            MessageAttributes=attributes,
            MessageDeduplicationId=request_id,
            MessageGroupId=source
        )

        return request_id, response

    @classmethod
    def get_message(cls, queue, number_of_messages=1):
        response = cls.SQS_CLIENT.receive_message(
            QueueUrl=queue,
            AttributeNames=['All'],
            MessageAttributeNames=[
                'source', 'request_id'
            ],
            MaxNumberOfMessages=number_of_messages
        )
        return response

    @classmethod
    def delete_message(cls, queue, receipt_handle):
        logger.debug(
            'Deleting from queue={} receipt_handle={}'.format(
                queue, receipt_handle
            )
        )
        response = cls.SQS_CLIENT.delete_message(
            QueueUrl=queue,
            ReceiptHandle=receipt_handle
        )
        return response

    @classmethod
    def poll_for_response(cls, queue, request_id):
        logger.debug('Polling for request_id={}'.format(request_id))
        attempts = 0
        complete = False
        while not complete:
            response = cls.get_message(queue, 1)

            if 'Messages' in response:
                received_request_id = cls._response_request_id(response)
                receipt_handle = cls._response_receipt_handle(response)
                if request_id == received_request_id:
                    cls.delete_message(queue, receipt_handle)
                    complete = True
                    return True

            if attempts < 180:
                attempts += 1
                sleep(5)
            else:
                return False

    @classmethod
    def _response_request_id(cls, response):
        message = response['Messages'][0]
        message_attributes = message['MessageAttributes']
        request_id = message_attributes['request_id']['StringValue']
        return request_id

    @classmethod
    def _response_receipt_handle(cls, response):
        message = response['Messages'][0]
        receipt_handle = message['ReceiptHandle']
        return receipt_handle

    @classmethod
    def _request_receipt_handle(cls, request):
        message = request['Records'][0]
        receipt_handle = message['receiptHandle']
        return receipt_handle


class SNS:
    SNS_CLIENT = client = boto3.client(
        'sns', endpoint_url='https://sns.eu-west-2.amazonaws.com/',
        region_name='eu-west-2')

    MAIN_ARN = f'arn:aws:sns:eu-west-2:{config.AWS_ACCOUNT_ID}:gndt-main.fifo'

    @ classmethod
    def send_message(cls, topic, body, attributes):
        response = cls.SNS_CLIENT.publish(
            TopicArn=topic,
            Message=body,
            MessageAttributes=attributes,
            MessageGroupId='gndt-main'
        )

        return response
