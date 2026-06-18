from flask import Flask, jsonify, render_template
import psutil
import sqlite3

app = Flask(__name__)

@app.route('/')
def dashboard():
    return render_template('dashboard.html')

@app.route('/api/live')
def live_stats():
    cpu  = psutil.cpu_percent(interval=0.5)
    ram  = psutil.virtual_memory().percent
    disk = psutil.disk_usage('C:\\').percent
    return jsonify({'cpu': cpu, 'ram': ram, 'disk': disk})

@app.route('/api/history')
def history():
    conn = sqlite3.connect('metrics.db')
    rows = conn.execute(
        'SELECT timestamp, cpu, ram, disk FROM metrics ORDER BY id DESC LIMIT 20'
    ).fetchall()
    conn.close()
    result = [{'time': r[0], 'cpu': r[1], 'ram': r[2], 'disk': r[3]} for r in rows]
    return jsonify(result[::-1])

if __name__ == '__main__':
    app.run(debug=True, port=5000)