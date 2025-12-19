import os

basedir = os.path.abspath(os.path.dirname(__file__))

ENV_BIND_IP = 'NDT_BIND_IP'
ENV_BIND_PORT = 'NDT_BIND_PORT'

ENV_DB_ENDPOINT = 'NDT_DB_ENDPOINT'
ENV_DB_PORT = 'NDT_DB_PORT'
ENV_DB_USER = 'NDT_DB_USER'
ENV_DB_PASS = 'NDT_DB_PASS'

ENV_FTP_HOST = 'NDT_FTP_HOST'
ENV_FTP_USER = 'NDT_FTP_USER'
ENV_FTP_PASS = 'NDT_FTP_PASS'

ENV_AWS_REGION = 'NDT_AWS_REGION'
ENV_AWS_USER_POOL_ID = 'NDT_AWS_USER_POOL_ID'
ENV_AWS_CLIENT_ID = 'NDT_AWS_CLIENT_ID'

ENV_AWS_ACCESS_KEY_ID = 'NDT_AWS_ACCESS_KEY_ID'
ENV_AWS_SECRET_ACCESS_KEY = 'NDT_AWS_SECRET_ACCESS_KEY'

ENV_S3_OUTPUT = 'NDT_S3_OUTPUT'
ENV_S3_REPORTS = 'NDT_S3_REPORTS'
ENV_S3_SIU_STATS = 'NDT_S3_SIU_STATS'

ENV_APP_ENV = 'NDT_APP_ENV'

ENV_AWS_ACCOUNT_ID = 'NDT_AWS_ACCOUNT_ID'

ENV_AWS_HOSTED_ZONE = 'NDT_AWS_HOSTED_ZONE'

ENV_AWS_S3_TEFUK_INPUT = 'NDT_S3_TEFUK_INPUT'

ENV_AWS_S3_BUCKET_PREFIX = 'NDT_S3_BUCKET_PREFIX'

try:
    APP_ENV = int(os.environ[ENV_APP_ENV])
except KeyError:
    # 0 = local, 1 = AWS test, 2 = AWS live
    APP_ENV = 0


try:
    BIND_IP = os.environ[ENV_BIND_IP]
    BIND_PORT = os.environ[ENV_BIND_PORT]
except KeyError:
    BIND_IP = '0.0.0.0'
    BIND_PORT = '7777'

try:
    DB_ENDPOINT = os.environ[ENV_DB_ENDPOINT]
    DB_PORT = os.environ[ENV_DB_PORT]
    DB_USER = os.environ[ENV_DB_USER]
    DB_PASS = os.environ[ENV_DB_PASS]
except KeyError:
    DB_ENDPOINT = 'localhost'
    DB_PORT = '5432'
    DB_USER = ''
    DB_PASS = ''

try:
    AWS_REGION = os.environ[ENV_AWS_REGION]
    AWS_USER_POOL_ID = os.environ[ENV_AWS_USER_POOL_ID]
    AWS_CLIENT_ID = os.environ[ENV_AWS_CLIENT_ID]
except KeyError:
    AWS_REGION = ''
    AWS_USER_POOL_ID = ''
    AWS_CLIENT_ID = ''

try:
    AWS_ACCESS_KEY_ID = os.environ[ENV_AWS_ACCESS_KEY_ID]
    AWS_SECRET_ACCESS_KEY = os.environ[ENV_AWS_SECRET_ACCESS_KEY]
except KeyError:
    AWS_ACCESS_KEY_ID = ''
    AWS_SECRET_ACCESS_KEY = ''

try:
    AWS_S3_OUTPUT = os.environ[ENV_S3_OUTPUT]
except KeyError:
    AWS_S3_OUTPUT = 'gndt-test-output'

try:
    AWS_S3_REPORTS = os.environ[ENV_S3_REPORTS]
except KeyError:
    AWS_S3_REPORTS = 'gndt-test-reports'

try:
    AWS_S3_SIU_STATS = os.environ[ENV_S3_SIU_STATS]
except KeyError:
    AWS_S3_SIU_STATS = 'gndt-test-network-data-siu-stats'

try:
    AWS_HOSTED_ZONE = os.environ[ENV_AWS_HOSTED_ZONE]
except KeyError:
    AWS_HOSTED_ZONE = ''


try:
    AWS_S3_TEFUK_INPUT = os.environ[ENV_AWS_S3_TEFUK_INPUT]
except KeyError:
    AWS_S3_TEFUK_INPUT = 'gndt-test-tefuk-input'


try:
    AWS_ACCOUNT_ID = os.environ[ENV_AWS_ACCOUNT_ID]
except KeyError:
    AWS_ACCOUNT_ID = '999999999999'

try:
    AWS_S3_BUCKET_PREFIX = os.environ[ENV_AWS_S3_BUCKET_PREFIX]
except KeyError:
    AWS_S3_BUCKET_PREFIX = 'gndt-test'


class LogLevels:
    def __init__(self):
        self.debug = 10
        self.info = 20
        self.warning = 30
        self.error = 40
        self.critical = 50


LOG_LEVEL = LogLevels().debug


OUTPUT_FOLDER = './output'
UPLOAD_FOLDER = './upload_store'
RAML_EXPORT_FOLDER = './raml_export'
BODA_INPUT = './boda_input'
BODA_OUTPUT = './boda_output'
FTP_FOLDER = './ftp_store'
DATABASE_FOLDER = './database_store'


NULL_VALUES = [None, 'N/A', 'n/a', 'N/a', 'n/A', 'NA', 'na']
