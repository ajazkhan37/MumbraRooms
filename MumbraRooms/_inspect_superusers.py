import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / 'db.sqlite3'

con = sqlite3.connect(DB_PATH)
cur = con.cursor()

# Superusers are stored on accounts_user.is_superuser
cur.execute(
    "SELECT username, email, is_superuser, is_active FROM accounts_user ORDER BY id"
)
rows = cur.fetchall()

print(f"DB: {DB_PATH}")
print(f"Total users: {len(rows)}")

superusers = [r for r in rows if r[2] == 1]
active_superusers = [r for r in superusers if r[3] == 1]

print(f"Superusers: {len(superusers)}")
if superusers:
    print("Superuser usernames:")
    for username, email, _, is_active in superusers:
        print(f" - {username} (active={bool(is_active)}, email={email})")

print(f"Active superusers: {len(active_superusers)}")
if active_superusers:
    print("Active superuser usernames:")
    for username, email, _, is_active in active_superusers:
        print(f" - {username} (email={email})")

