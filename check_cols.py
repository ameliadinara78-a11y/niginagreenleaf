import sqlite3
import os

db_path = 'db.sqlite3'
if os.path.exists(db_path):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("PRAGMA table_info(catalog_product)")
    cols = [c[1] for c in cursor.fetchall()]
    print(f"Columns for catalog_product: {cols}")
    conn.close()
else:
    print("Database not found!")
