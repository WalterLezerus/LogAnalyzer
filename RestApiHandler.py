from flask import Flask, request, jsonify, send_from_directory
from processer import analyize_log
import os

app = Flask(__name__)

@app.route("/")
def index():
    return send_from_directory("frontend", "index.html")

@app.route("/script.js")
def script():
    return send_from_directory("frontend", "script.js")

@app.route('/analyze', methods=['POST'])
def analyze():
    log_name = request.json.get('log_name')
    if not log_name:
        return jsonify({'error': 'Log name is required'}), 400
    
    result = analyize_log(log_name)
    if result is int:
        if result == 404:
            return jsonify({'error': 'Log file not found'}), 404

    return jsonify(result)

@app.route("/logs", methods=["GET"])
def get_logs():
    logs_dir = os.path.join(os.path.dirname(__file__), "logs")
    print(logs_dir)
    print(os.listdir(logs_dir))
    files = [f for f in os.listdir(logs_dir) if f.endswith(".txt")]
    return jsonify({"files": files})


if __name__ == "__main__":
    app.run(debug=True, port=5000)