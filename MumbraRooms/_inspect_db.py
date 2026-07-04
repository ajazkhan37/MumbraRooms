import sqlite3
from pathlib import Path

db = Path(__file__).resolve().parent / 'db.sqlite3'
con = sqlite3.connect(db)
cur = con.cursor()
cur.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")
rows = cur.fetchall()
print(f"DB: {db}")
print('tables_count:', len(rows))
print('tables_first_200:')
for (name,) in rows[:200]:
    print(' -', name)

