from flask import Flask, request, jsonify
import os, json
from cryptography.fernet import Fernet

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Load encryption key
with open(os.path.join(BASE_DIR, "secret.key"), "rb") as f:
    KEY = f.read()

fernet = Fernet(KEY)

LOG_FILE = os.path.join(BASE_DIR, "c2_logs.jsonl")

def log_event(event):
    with open(LOG_FILE, "a") as f:
        f.write(json.dumps(event) + "\n")

@app.route("/beacon", methods=["POST"])
def beacon():
    try:
        encrypted_data = request.data
        decrypted_json = fernet.decrypt(encrypted_data).decode()
        data = json.loads(decrypted_json)

        log_event(data)
        return jsonify({"status": "OK", "message": "Beacon received"})
    
    except Exception as e:
        return jsonify({"status": "error", "error": str(e)}), 400


if __name__ == "__main__":
    cert = os.path.join(BASE_DIR, "c2_cert.pem")
    key = os.path.join(BASE_DIR, "c2_key.pem")
    app.run(host="0.0.0.0", port=5443, ssl_context=(cert, key))
