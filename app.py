from flask import Flask, render_template, jsonify
from monitor.metrics import get_all_metrics

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/metrics')
def metrics():
    return jsonify(get_all_metrics())

if __name__ == '__main__':
    app.run(debug=True, port=5000)
