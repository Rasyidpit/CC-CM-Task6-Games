import json
import boto3
import uuid

sqs = boto3.client('sqs')
dynamodb = boto3.resource('dynamodb')

# GANTI 2 KONFIGURASI DI BAWAH INI SESUAI PUNYA KELOMPOK KALIAN
SQS_QUEUE_URL = 'ISI_URL_SQS_QUEUE_KALIAN_DISINI'
TABLE_NAME = 'CloudTap-Leaderboard-NamaKelompok'

def lambda_handler(event, context):
    # API Gateway HTTP API v2 menggunakan requestContext.http.method & rawPath
    http_info = event.get('requestContext', {}).get('http', {})
    method = http_info.get('method', '')
    path = event.get('rawPath', '')

    try:
        # ROUTE 1: POST /score -> Kirim skor ke antrean SQS
        if method == 'POST' and path.endswith('/score'):
            body = json.loads(event.get('body') or '{}')
            nama = str(body.get('nama', 'Player')).strip()[:25] or 'Player'
            kelompok = str(body.get('kelompok', '-')).strip()[:25] or '-'
            skor = int(body.get('skor', 0))
            id_skor = f"TAP-{str(uuid.uuid4())[:6].upper()}"

            pesan = {
                'id_skor': id_skor,
                'nama': nama,
                'kelompok': kelompok,
                'skor': skor
            }

            sqs.send_message(
                QueueUrl=SQS_QUEUE_URL,
                MessageBody=json.dumps(pesan)
            )

            return {
                'statusCode': 200,
                'headers': {'Content-Type': 'application/json'},
                'body': json.dumps({
                    'status': 'OK',
                    'id_skor': id_skor,
                    'pesan': f'Skor {skor} milik {nama} berhasil masuk antrean SQS!'
                })
            }

        # ROUTE 2: GET /leaderboard -> Ambil Top 10 skor tertinggi dari DynamoDB
        elif method == 'GET' and path.endswith('/leaderboard'):
            table = dynamodb.Table(TABLE_NAME)
            items = table.scan().get('Items', [])

            # Konversi Decimal ke int agar aman di-serialize JSON
            leaderboard = []
            for item in items:
                leaderboard.append({
                    'id_skor': item.get('id_skor', ''),
                    'nama': item.get('nama', 'Player'),
                    'kelompok': item.get('kelompok', '-'),
                    'skor': int(item.get('skor', 0)),
                    'waktu': item.get('waktu', '')
                })

            leaderboard.sort(key=lambda x: x['skor'], reverse=True)

            return {
                'statusCode': 200,
                'headers': {'Content-Type': 'application/json'},
                'body': json.dumps({'leaderboard': leaderboard[:10]})
            }

        else:
            return {
                'statusCode': 404,
                'headers': {'Content-Type': 'application/json'},
                'body': json.dumps({'error': f'Route {method} {path} tidak ditemukan.'})
            }

    except Exception as e:
        return {
            'statusCode': 500,
            'headers': {'Content-Type': 'application/json'},
            'body': json.dumps({'error': str(e)})
        }
