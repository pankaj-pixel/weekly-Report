import json
import re
import time

import boto3
import common.config as config

ecs_client = boto3.client('ecs')
ec2_client = boto3.client('ec2')
ec2_resource = boto3.resource('ec2')


def instance_setup(event, context):
    ebs_volume_size = event['ebs_volume_size'] or 50
    cluster_name = event['cluster_name'] or 'dynamic-cluster'
    instance_type = event['instance_type'] or 't3.micro'

    response = ecs_client.create_cluster(
        clusterName=cluster_name
    )

    response = ec2_client.run_instances(
        BlockDeviceMappings=[
            {
                'DeviceName': '/dev/xvda',
                'Ebs': {
                    'VolumeSize': ebs_volume_size,
                    'VolumeType': 'gp2'
                }
            },
        ],
        InstanceType=instance_type,
        LaunchTemplate={
            'LaunchTemplateName': 'ecs-task-launch-template'
        },
        MaxCount=1,
        MinCount=1,
        UserData="#!/bin/bash \n echo ECS_CLUSTER=" +
        cluster_name + " >> /etc/ecs/ecs.config"
    )

    instance_id = response['Instances'][0]['InstanceId']

    instance = ec2_resource.Instance(instance_id)

    while instance.state['Code'] != 16:
        time.sleep(10)
        instance = ec2_resource.Instance(instance_id)

    response = ecs_client.list_container_instances(
        cluster=cluster_name,
    )

    cluster_container_instances = response['containerInstanceArns']

    regexp = r'\/{}\/'.format(cluster_name)

    instance_initialising = True

    while instance_initialising:
        for container_instance in cluster_container_instances:
            if re.search(regexp, container_instance):
                instance_initialising = False
            else:
                time.sleep(10)

        response = ecs_client.list_container_instances(
            cluster=cluster_name,
        )
        cluster_container_instances = response['containerInstanceArns']

    return {
        'statusCode': 200,
        'body': json.dumps('ec2 {} is running'.format(instance_id))
    }


def terminate_ec2_instances(ec2_instances):
    terminated = [
        instance.state['Code'] == 48
        for instance in [
            ec2_resource.Instance(instance_id)
            for instance_id in ec2_instances
        ]
    ]

    return terminated


def instance_teardown(event, context):
    cluster_name = event['cluster_name']

    response = ecs_client.list_container_instances(
        cluster=cluster_name
    )

    if response["containerInstanceArns"]:
        container_instance_resp = ecs_client.describe_container_instances(
            cluster=cluster_name,
            containerInstances=response["containerInstanceArns"]
        )

        ec2_instances = [
            ec2_instance["ec2InstanceId"]
            for ec2_instance in container_instance_resp["containerInstances"]
        ]

        ec2_client.terminate_instances(
            DryRun=False,
            InstanceIds=ec2_instances
        )

        terminated = terminate_ec2_instances(ec2_instances)

        while not all(terminated):
            time.sleep(10)
            terminated = terminate_ec2_instances(ec2_instances)

    response = ecs_client.delete_cluster(
        cluster=cluster_name
    )

    return {
        'statusCode': 200,
        'body': json.dumps('cluster {} is deleted'.format(cluster_name))
    }


sfn_client = boto3.client('stepfunctions', region_name='eu-west-2')
ecs_client = boto3.client('ecs', region_name='eu-west-2')
sfn_arn = f'arn:aws:states:eu-west-2:{config.AWS_ACCOUNT_ID}:stateMachine:' \
          'manage-ecs-task'


def execute_sfn(input, label='ECS task', poll_interval=600):
    response = sfn_client.start_execution(
        stateMachineArn=sfn_arn,
        input=json.dumps(input)
    )

    execution_arn = response['executionArn']
    # logging.info('SFN executionArn = {}'.format(execution_arn))

    status = execution_status(execution_arn)

    while status == 'RUNNING':
        time.sleep(poll_interval)
        status = execution_status(execution_arn)

    if status != 'SUCCEEDED':
        raise Exception('{} failed...'.format(label))

    return 'Completed'


def execution_status(execution_arn):
    status = sfn_client.list_executions(stateMachineArn=sfn_arn)
    execution = [
        execution for execution in status.get('executions', [])
        if execution['executionArn'] == execution_arn
    ]
    if len(execution) > 1:
        raise Exception('Task is executing more than one instance...')

    return execution[0]['status']


def task_definition(prefix=None):
    if prefix is None:
        response = ecs_client.list_task_definitions(
            status='ACTIVE',
            sort='DESC'
        )
    else:
        response = ecs_client.list_task_definitions(
            familyPrefix=prefix,
            status='ACTIVE',
            sort='DESC'
        )

    definitions = response['taskDefinitionArns']

    if len(definitions) > 0:
        return definitions[0]

    return ''


def ericsson_bulk_import():
    try:
        input = {
            "cluster_name": "ericsson-boda-parser",
            "comment": "Boda parser workflow",
            "ebs_volume_size": 50,
            "ecs_task_timeout": 2400,
            "instance_type": "t3.micro",
            "launch_type": "EC2",
            "task_definition": task_definition(prefix='boda-parser')
        }
        execute_sfn(input, 'Boda parser')

        input = {
            "cluster_name": "ericsson-csv-import",
            "comment": "CMBulk CSV import workflow",
            "ebs_volume_size": 50,
            "ecs_task_timeout": 18000,
            "instance_type": "t3.micro",
            "launch_type": "EC2",
            "task_definition": task_definition(prefix='import-csv')
        }
        execute_sfn(input, 'CSV import')
        return 'Completed'
    except Exception as e:
        # logging.debug('Ericsson bulk CM import failed: {}'.format(e))
        return str(e)


def nokia_bulk_import():
    try:
        input = {
            "cluster_name": "nokia-cmbulk-import",
            "comment": "CMBulk RAML import workflow",
            "ebs_volume_size": 50,
            "ecs_task_timeout": 18000,
            "instance_type": "t3.micro",
            "launch_type": "EC2",
            "task_definition": task_definition(prefix='import-raml')
        }
        execute_sfn(input, 'RAML import')
        return 'Completed'
    except Exception as e:
        # logging.debug('Nokia bulk CM import failed: {}'.format(e))
        return str(e)
