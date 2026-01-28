import csv
import sqlite3
from pathlib import Path

DB_PATH = 'db/finance.db'
CSV_PATH = 'data/fio_test.csv'

ACCOUNT_NAME = "Fio Bank Account"

conn = sqlite3.connect(DB_PATH)
conn.execute("PRAGMA foreign_keys = ON")
cursor = conn.cursor()

cursor.execute("""
INSERT OR IGNORE INTO accounts (name, type, owner)
VALUES (?, ?, ?)
               """,(ACCOUNT_NAME, "checking", "family"))

cursor.execute(
    "SELECT id FROM accounts WHERE name = ?",
    (ACCOUNT_NAME,)
)
account_id = cursor.fetchone()[0]

with open(CSV_PATH, newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        try:
            cursor.execute("""
            INSERT INTO transactions
                (date, amount, currency, merchant, note, account_id)
            VALUES (?, ?, ?, ?, ?, ?)
            """, (
                row["date"],
                float(row["amount"]),
                row["currency"],
                row["merchant"],
                row.get("note"),
                account_id
            ))
        except sqlite3.IntegrityError:
            pass

conn.commit()
conn.close()

print("Import completed.")