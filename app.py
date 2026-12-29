"""RentWise web application and prediction endpoint."""
import json
import os
from pathlib import Path
from flask import Flask, render_template, request
from predictor import predict

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 8192
model = json.loads(Path(app.static_folder, 'model.json').read_text(encoding='utf8'))


@app.get('/')
def home():
    return render_template('index.html')


@app.get('/health')
def health():
    return {'status': 'ok', 'records': model['n'], 'localities': len(model['cities'])}

@app.post('/api/predict')
def estimate():
    try:
        price = predict(model, request.get_json(silent=True))
    except ValueError as exc:
        return {'error': str(exc)},400
    return {'monthly_rent_inr':price, 'dataset_release': 2023}

if __name__ == '__main__':
    from waitress import serve
    serve (app, host=os.getenv('HOST', '127.0.0.1'), port=int(os.getenv('PORT', 5000)))
