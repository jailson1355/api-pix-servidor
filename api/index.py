from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)

# Replace later with your Asaas Sandbox token
ASAAS_TOKEN = "$aact_hmlg_000MzkwODA2MWY2OGM3MWRlMDU2NWM3MzJlNzZmNGZhZGY6OjBlMmM4MmYxLTY3OGEtNGEwOS1iY2Y2LWQ3MGUwZDJkN2Y1Nzo6JGFhY2hfMzUyMzQyMWMtNWRkMC00NzM0LThiYjUtYzBhNDk3ZTMyMzA4"

HEADERS = {
"access_token": ASAAS_TOKEN,
"Content-Type": "application/json"
}

@app.route('/api/criar-pix', methods=['POST', 'GET'])
def gerencia_pix():
If request.method == 'GET':
id_cobranca = request.args.get('id')
url_status = f" https://sandbox.asaas.com/api/v3/payments/{id_cobranca} "
response = requests.get(url_status, headers=HEADERS)
data = response.json()

final_status = 'pending'
if data.get('status') is in ['RECEIVED', 'CONFIRMED']:
final_status = 'approved'

return jsonify({"status": final_status})

received_data = request.get_json()
value = received_data.get('value')
description = received_data.get('description', 'Sales Simulation')

payment_payload = {
"Billing Type": "PIX",
"value": float(value),
"Due Date": "2030-12-31",
"description": description,
"client": "00000000000"
}

create_url = " https://sandbox.asaas.com/api/v3/payments "
create_response = requests.post (create_url, json=payload_cobranca, headers=HEADERS)
dados_cobranca = resposta_criar.json()

id_pagamento = dados_cobranca.get('id')

url_qrcode = f" https://sandbox.asaas.com/api/v3/payments/{id_pagamento}/pixQrCode "
resposta_qrcode = requests.get(url_qrcode, headers=HEADERS)
dados_qrcode = resposta_qrcode.json()

= {
"id": id_pagamento,
"qr_code": dados_qrcode.get("payload")
}

retorno jsonify(retorno)