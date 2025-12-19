import gzip
import logging
from io import BytesIO

import boto3
from common.aws.lambdautils import status400, UPLOAD_HEADERS

logger = logging.getLogger()
logger.setLevel(logging.INFO)

s3_client = boto3.client('s3')
s3_resource = boto3.resource('s3')


def unzip_streaming_object(source_bucket, source_key,
                           target_bucket, target_key):

    logger.info('Downloading {} from S3...'.format(source_key))

    zipped_obj = s3_client.get_object(Bucket=source_bucket, Key=source_key)
    buffer = BytesIO(zipped_obj['Body'].read())

    logger.info('Creating gz file obj...')
    file_obj = gzip.GzipFile(None, 'rb', fileobj=buffer)

    s3_client.upload_fileobj(
        Fileobj=file_obj,
        Bucket=target_bucket,
        Key=target_key
    )

    return {
        'statusCode': 200,
        'body': 'A file {} was put in S3 {}!'.format(
            target_key, target_bucket)
    }


def query_string_parameters(event):
    query_params = event.get('queryStringParameters', None)
    return query_params


def headers(event):
    headers = event.get('headers', None)
    return headers


def presigned_upload(event, target_bucket):
    event_headers = headers(event)
    if headers is None:
        return status400()

    filename = event_headers.get('upload-file', None)
    if filename is None:
        return status400()

    params = {
        'Bucket': target_bucket,
        'Key': filename
    }

    return presigned_url('put_object', params)


def presigned_download(filename, source_bucket):
    if filename is None:
        return status400()

    params = {
        'Bucket': source_bucket,
        'Key': filename
    }

    return presigned_url('get_object', params)


def presigned_url(method, params, expires_in=60000):
    url = s3_client.generate_presigned_url(
        ClientMethod=method,
        Params=params,
        ExpiresIn=expires_in
    )

    return {
        'statusCode': 202,
        'body': url,
        'headers': UPLOAD_HEADERS
    }
