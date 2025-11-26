from flask import Flask, render_template, request, jsonify
import requests
import os

app = Flask(__name__)

# URL бэкенд сервиса
BACKEND_URL = os.getenv('BACKEND_URL', 'http://backend:5000')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/tasks', methods=['GET'])
def get_tasks():
    try:
        response = requests.get(f'{BACKEND_URL}/api/tasks')
        return jsonify(response.json()), response.status_code
    except requests.exceptions.RequestException as e:
        return jsonify({'error': 'Backend service unavailable'}), 503

@app.route('/api/tasks', methods=['POST'])
def add_task():
    try:
        response = requests.post(f'{BACKEND_URL}/api/tasks', json=request.json)
        return jsonify(response.json()), response.status_code
    except requests.exceptions.RequestException as e:
        return jsonify({'error': 'Backend service unavailable'}), 503

@app.route('/api/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    try:
        response = requests.put(f'{BACKEND_URL}/api/tasks/{task_id}', json=request.json)
        return jsonify(response.json()), response.status_code
    except requests.exceptions.RequestException as e:
        return jsonify({'error': 'Backend service unavailable'}), 503

@app.route('/api/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    try:
        response = requests.delete(f'{BACKEND_URL}/api/tasks/{task_id}')
        return jsonify(response.json()), response.status_code
    except requests.exceptions.RequestException as e:
        return jsonify({'error': 'Backend service unavailable'}), 503

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'healthy', 'service': 'frontend'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000, debug=True)