# server/poison_pill.py
import os
import shutil
import psutil

def wipe_system():
    """Уничтожает данные (в реальности — HSM wipe)"""
    print("⚠️ Запуск 'ядовитой таблетки'...")
    # Очистка памяти
    global MESSAGES
    MESSAGES = []
    # В реальности: wipe HSM, shutdown, send alert
    with open("/tmp/digital-fortress-destroyed", "w") as f:
        f.write("System wiped at " + str(time.time()))
    os._exit(1)