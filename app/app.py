import json
import os
import uuid

import boto3
import common.config as config
import common.utils.format as format
import helpers
import report
from common.configuration import parameter_value
from common.database import db
from common.database.models.reporting import ReportDefinitionsTable
from common.logs import create_logging
from common.tasks.asynctask import FAILURE, PENDING, SUCCESS, async_task

SERVICE = 'reporting'
logger = create_logging(SERVICE)

s3_client = boto3.client('s3')

S3_BUCKET = '-'.join(
    [config.AWS_S3_BUCKET_PREFIX, 'reports']
)


TECHNOLOGIES = {
    1: 'LTE',
    2: 'WCDMA',
    4: 'GSM',
    8: 'NR5G',
    9: 'LTE + NR5G'
}


definitions_table = ReportDefinitionsTable()

REPORT_DEFINITIONS = definitions_table.select(order_by=['id'])


def report_sources(vendor):
    return {
        (report.name, report.short_label): report.sql
        for report in REPORT_DEFINITIONS
        if report.vendor == vendor
    }


def upload_report(file):
    key = os.path.basename(file)
    s3_client.upload_file(file, S3_BUCKET, key)
    return True


def vendor_name(id):
    vendors = {
        1: 'Nokia',
        2: 'Ericsson'
    }
    return vendors.get(id, 'ACME')


def ericsson_report(name, sql, filename):
    rep = report.Report(filename)

    data = db.query(sql, ())
    section = report.Section(name, data)

    if name in ['performance_report', 't20_report']:
        section.header_style = report.genesis_vertical_header()
    else:
        section.header_style = report.genesis_standard_header()
    section.data_style = report.genesis_standard_data()
    rep.add_section(section)

    rep.add_style(report.genesis_vertical_header())
    rep.add_style(report.genesis_standard_header())
    rep.add_style(report.genesis_standard_data())

    rep.create_report()
    rep.format()
    saved_file = rep.save_report()
    upload_report(saved_file)
    return 'Generated Ericsson report {}'.format(rep.title)


def nokia_report(name, sql, filename):
    rep = report.Report(filename)

    data = db.query(sql, ())
    section = report.Section(name, data)

    if name == 'lte':
        section.concealed_columns = [13]
        section.advanced_style = report.TefNokiaLte19()
        section.freezepane = 'D4'
    elif name == 'fiveg':
        section.concealed_columns = [12]
        section.advanced_style = report.TefNokiaNR19()
        section.freezepane = 'C3'
    elif name == 'lte_audit':
        section.advanced_style = report.AdvancedStyle()
        section.freezepane = 'E2'
    elif name == 'lte_audit_detail':
        section.advanced_style = report.AdvancedStyle()
        section.freezepane = 'E2'
    elif name == 'wcdma_report':
        section.concealed_columns = [2, 1]
        section.advanced_style = report.AdvancedStyle()
        section.freezepane = 'D2'
    section.data_style = report.genesis_standard_data()
    section.header_style = report.genesis_standard_header()
    rep.add_section(section)

    rep.add_style(report.genesis_standard_header())
    rep.add_style(report.genesis_standard_data())

    rep.create_report()
    rep.format()
    saved_file = rep.save_report()
    upload_report(saved_file)
    return 'Generated Nokia report {}'.format(rep.title)


def generate_reports(vendor):
    output_files = []

    sources = report_sources(vendor)

    if len(sources) > 0:
        for item_ids, sql in sources.items():
            name, label = item_ids

            vendor_label = vendor_name(vendor).lower()
            week = '{:02d}'.format(format.week_number())
            year = format.year()

            filename = f'o2_opt_{vendor_label}_report_week_{week}_{year}_{name}'

            output_files.append(filename)
            payload = {
                'name': name,
                'label': label,
                'vendor': vendor,
                'filename': filename
            }
            payload = json.dumps(payload).encode()

            task_id = str(uuid.uuid4())
            task_name = 'Report Generation'

            task_obj = async_task(task_id)
            task_obj.pre_run(
                logger, loghandlers=logger.handlers, name=task_name)

            task_data = {
                'service': 'reporting',
                'endpoint': 'aws:events',
                'user': 'system',
                'status': 'CREATED',
                'info': f'Accepted task {task_id} for {filename}',
                'callback_url': None,
                'logs_url': None
            }
            task_obj = async_task(task_id, task_data)

            task_obj.update_status(PENDING)
            try:
                if vendor == 1:
                    if name.lower() == 'lte':
                        nokia_vf_mme_pool()
                    value = nokia_report(name, sql, filename)
                else:
                    value = ericsson_report(name, sql, filename)
                result = 'SUCCESS'
                task_obj.update_status(SUCCESS)
            except Exception as error:
                result = 'FAILURE'
                task_obj.update_status(FAILURE)
                value = str(error)
            finally:
                task_obj.post_run(logger, result, value)
                task_obj.update_active(False)

            logger.info(f'Report generation complete for {name}...')

        return f'Generated {vendor_name(vendor)} reports {output_files}.'

    return 'No {} reports to generate...'.format(vendor_name(vendor))


def nokia_vf_mme_pool():
    def has_vf(r):
        truthiness = {True for x in headers if r[x] is not None}
        if True in truthiness:
            return True
        return False

    def match_set(r):
        import re
        ip_pattern = '^([0-9]{1,3}\\.){3}[0-9]{1,3}$'
        data = [x for x in r if re.match(ip_pattern, str(x))]
        data_set = set(data)
        if len(data) == len(south_set) and data_set == south_set:
            return 'South'
        elif len(data) == len(north_set) and data_set == north_set:
            return 'North'
        else:
            if data_set.issubset(south_set):
                return 'South (missing: {})'.format(south_set - data_set)
            elif data_set.issubset(north_set):
                return 'North (missing: {})'.format(north_set - data_set)
            elif south_set.issubset(data_set):
                return 'South (additional: {})'.format(data_set - south_set)
            elif north_set.issubset(data_set):
                return 'North (additional: {})'.format(data_set - north_set)
            else:
                return 'Unknown Mix ({})'.format(data_set)

    def match_nbiot_set(r):
        import re
        ip_pattern = '^([0-9]{1,3}\\.){3}[0-9]{1,3}$'
        data = [x for x in r if re.match(ip_pattern, str(x))]
        data_set = set(data)
        if len(data) == len(nbiot_set) and data_set == nbiot_set:
            return 'NB-IoT'
        else:
            if data_set.issubset(nbiot_set):
                return 'NB-IoT (missing: {})'.format(nbiot_set - data_set)
            elif nbiot_set.issubset(data_set):
                return 'NB-IoT (additional: {})'.format(data_set - nbiot_set)
            else:
                return 'Unknown ({})'.format(data_set)

    logger.debug('Processing VF MME pools...')
    north_value = parameter_value('NOKIA_VF_MME_POOL_NORTH')
    north_set = set(json.loads(north_value))

    south_value = parameter_value('NOKIA_VF_MME_POOL_SOUTH')
    south_set = set(json.loads(south_value))

    nbiot_value = parameter_value('NOKIA_VF_MME_POOL_NBIOT')
    nbiot_set = set(json.loads(nbiot_value))

    raw_mme_df = helpers.pandas_dataframe_from_sql(
        'SELECT * FROM reporting.nok_lte19_mme'
    )

    headers = ['MME_IP_PRIM_ADDR_{}'.format(x) for x in range(8, 16)]

    vf_mme_df = raw_mme_df[raw_mme_df.apply(has_vf, axis=1)]
    headers.append('root_id')
    vf_mme_df = vf_mme_df[headers]
    vf_mme_df['pool'] = vf_mme_df.apply(match_set, axis=1)

    headers = ['MME_IP_PRIM_ADDR_{}'.format(x) for x in range(16, 18)]

    vf_nbiot_mme_df = raw_mme_df[raw_mme_df.apply(has_vf, axis=1)]
    headers.append('root_id')
    vf_nbiot_mme_df = vf_nbiot_mme_df[headers]
    vf_nbiot_mme_df['pool'] = vf_nbiot_mme_df.apply(match_nbiot_set, axis=1)

    table = helpers.etl_from_dataframe(vf_mme_df[['root_id', 'pool']])
    nbiot_table = helpers.etl_from_dataframe(
        vf_nbiot_mme_df[['root_id', 'pool']])
    helpers.etl_to_db(table, 'vf_mme_pool', 'tefuk')
    helpers.etl_to_db(nbiot_table, 'vf_mme_nbiot_pool', 'tefuk')


def app():
    results = []
    for vendor in [1, 2]:
        result = generate_reports(vendor)
        results.append(result)

    return results


if __name__ == "__main__":
    logger.info('App is running...')
    app()
    logger.info('App is terminating...')
