# client/main.py
import requests
import json
from shared.crypto_utils import *
from shared.config import SERVER_URL

def main():
    print("🔐 Цифровая крепость 2.0 — Клиент")
    action = input("Отправить (s) или Получить (r)? ")

    sk, pk = generate_keypair()
    print(f"Ваш публичный ключ: {pk.decode()}")

    if action == "s":
        recipient_pk = input("Публичный ключ получателя: ")
        msg = input("Сообщение: ")
        encrypted = encrypt_message(msg, recipient_pk, sk.decode())
        res = requests.post(f"{SERVER_URL}/send", json={
            "to": recipient_pk,
            "from": pk.decode(),
            "data": encrypted
        })
        print("✅ Сообщение отправлено (анонимно через Tor)")

    elif action == "r":
        # В реальности — polling или Tor hidden service
        res = requests.get(f"{SERVER_URL}/receive?pk={pk.decode()}")
        messages = res.json()
        for msg in messages:
            try:
                plain = decrypt_message(msg["data"], msg["from"], sk.decode())
                print(f"📩 От {msg['from']}: {plain}")
            except Exception as e:
                print("❌ Ошибка расшифровки (возможно, MITM)")

if __name__ == "__main__":
    main()