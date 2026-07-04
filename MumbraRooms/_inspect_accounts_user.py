import sqlite3
from pathlib import Path

db = Path('c:/RentNest/MumbraRooms/db.sqlite3')
con = sqlite3.connect(db)
cur = con.cursor()
cur.execute("PRAGMA table_info('accounts_user')")
cols = cur.fetchall()
print('DB', db)
print('accounts_user columns:', len(cols))
print([c[1] for c in cols])

