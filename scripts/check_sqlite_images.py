import sqlite3
import os

db_paths = [
    r'data\database\37a64e83-514d-4b00-b90a-9af172dacdd6\9bcfb0b0-2cd2-11f1-9b4b-6fef85f604f9_2026-2027.db',
    r'C:\SKS Market\Data\database\37a64e83-514d-4b00-b90a-9af172dacdd6\9bcfb0b0-2cd2-11f1-9b4b-6fef85f604f9_2026-2027.db',
]
for dp in db_paths:
    if os.path.exists(dp):
        print('DB exists:', dp)
        conn = sqlite3.connect(dp)
        cur = conn.cursor()
        tables = [r[0] for r in cur.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()]
        print('Tables with Image/Product:', [t for t in tables if 'image' in t.lower() or 'prod' in t.lower()])
        if 'ProductImageMaster' in tables:
            rows = cur.execute('SELECT product_id, barcode, image_url, category, updated_at FROM ProductImageMaster').fetchall()
            print('ProductImageMaster rows:', len(rows))
            for r in rows[:30]:
                print(' ', r)
        conn.close()
    else:
        print('DB missing:', dp)
