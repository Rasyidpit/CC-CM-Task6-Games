import json
import boto3
from datetime import datetime

dynamodb = boto3.resource('dynamodb')

# GANTI DENGAN NAMA TABEL DYNAMODB KELOMPOK KALIAN
TABLE_NAME = 'CloudTap-Leaderboard-NamaKelompok'

def lambda_handler(event, context):
    table = dynamodb.Table(TABLE_NAME)

    for record in event.get('Records', []):
        data = json.loads(record['body'])

        table.put_item(Item={
            'id_skor': data['id_skor'],
            'nama': data['nama'],
            'kelompok': data['kelompok'],
            'skor': int(data['skor']),
            'waktu': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })

    return {'statusCode': 200, 'body': 'Skor berhasil disimpan ke DynamoDB!'}
