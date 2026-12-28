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


