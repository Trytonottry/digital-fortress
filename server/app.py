# server/app.py
from flask import Flask, request, jsonify
from shared.crypto_utils import *
import storage
import poison_pill

app = Flask(__name__)
MESSAGES = []  # В реальности — IPFS или временный RAM

@app.route('/send', methods=['POST'])
def send():
    data = request.json
    MESSAGES.append(data)
    # Загружаем в IPFS
    cid = storage.save_to_ipfs(json.dumps(data))
    return jsonify({"status": "ok", "cid": cid})

@app.route('/receive', methods=['GET'])
def receive():
    pk = request.args.get('pk')
    filtered = [m for m in MESSAGES if m['to'] == pk]
    return jsonify(filtered)

@app.route('/poison-pill', methods=['POST'])
def trigger_poison_pill():
    """Запуск самоуничтожения"""
    password = request.json.get("password")
    if password == "0xDEADBEEF":  # В реальности — сложный ключ
        poison_pill.wipe_system()
        return jsonify({"status": "💥 Крепость уничтожена"})
    return jsonify({"error": "Неверный пароль"}), 403

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)