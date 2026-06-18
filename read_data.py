import sqlite3

conn = sqlite3.connect('metrics.db')

rows = conn.execute(
    'SELECT * FROM metrics ORDER BY id DESC LIMIT 10'
).fetchall()

print(f"{'ID':<5} {'Timestamp':<22} {'CPU':>6} {'RAM':>6} {'Disk':>6}")
print("-" * 50)

for row in rows:
    print(f"{row[0]:<5} {row[1]:<22} {row[2]:>5}%  {row[3]:>5}%  {row[4]:>5}%")