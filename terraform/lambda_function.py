import boto3
import urllib.parse
import os

s3 = boto3.client('s3')
sns = boto3.client('sns')

def lambda_handler(event, context):
    dest_bucket = os.environ['DEST_BUCKET']
    topic_arn = os.environ['TOPIC_ARN']

    for record in event['Records']:
        src_bucket = record['s3']['bucket']['name']
        key = urllib.parse.unquote_plus(record['s3']['object']['key'], encoding='utf-8')
        print("Копіюємо файл: " + key)
        copy_source = {'Bucket': src_bucket, 'Key': key}
        s3.copy_object(CopySource=copy_source, Bucket=dest_bucket, Key=key)
        msg = "Файл " + key + " скопійовано у бакет " + dest_bucket
        sns.publish(TopicArn=topic_arn, Message=msg, Subject="Lab 3 S3 Copy")
        
    return {"status": "success"}