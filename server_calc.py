from flask import Flask, request, jsonify
import math

app = Flask(__name__)


@app.route('/api/add', methods=['POST'])
def add():
  data = request.get_json()
  return jsonify({'result': data['a'] + data['b']})

@app.route('/api/sub', methods=['POST'])
def sub():
  data = request.get_json()
  return jsonify({'result': data['a'] - data['b']})

@app.route('/api/mul', methods=['POST'])
def mul():
  data = request.get_json()
  return jsonify({'result': data['a'] * data['b']})

@app.route('/api/div', methods=['POST'])
def div():
  data = request.get_json()
  if data['b'] == 0:
    return jsonify({'error': 'Divisao por zero'}), 400
  return jsonify({'result': data['a'] / data['b']})

@app.route('/api/evaluate', methods=['POST'])
def evaluate():
  data = request.get_json()
  expression = data.get('expression', '')
  try:
    result = eval(expression, {"__builtins__": None}, {"math": math})
    return jsonify({'result': result})
  except Exception as e:
    return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
  print("Servidor rodando na porta 5000...")
  app.run(debug=True, port=5000, ssl_context='adhoc')