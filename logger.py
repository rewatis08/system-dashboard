import sqlite3
import psutil
import time
from datetime import datetime

conn = sqlite3.connect('metrics.db')

conn.execute('''
    CREATE TABLE IF NOT EXISTS metrics (
        id        INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT,
        cpu       REAL,
        ram       REAL,
        disk      REAL
    )
''')
conn.commit()

print("Database ready. Logging every 60 seconds...")
print("Press Ctrl+C to stop.\n")

while True:
    cpu  = psutil.cpu_percent(interval=1)
    ram  = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent
    ts   = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    conn.execute(
        'INSERT INTO metrics VALUES (NULL, ?, ?, ?, ?)',
        (ts, cpu, ram, disk)
    )
    conn.commit()

    print(f"[{ts}]  CPU: {cpu}%  RAM: {ram}%  Disk: {disk}%  — saved!")
    time.sleep(60)