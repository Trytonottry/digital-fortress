# 🔐 Цифровая крепость 2.0

> "Шифр, который нельзя взломать, — это не алгоритм. Это принцип."

Прототип защищённой системы обмена сообщениями с использованием современных методов ИБ.

## 🧩 Фичи
- ✅ Сквозное шифрование (libsodium)
- ✅ Анонимность (Tor)
- ✅ Децентрализация (IPFS)
- ✅ "Ядовитая таблетка"
- ✅ Docker & Tor

## 🚀 Запуск

```bash
git clone https://github.com/Trytonottry/digital-fortress.git
cd digital-fortress/python
docker-compose up --build
```

Затем запустите клиент:
```bash
python client/main.py
```

## 📄 Документация 

См. docs/README.md 
## 🛡️ Безопасность 

    Используется Curve25519, AES-256-GCM
    Никаких логов
    Открытый код
     