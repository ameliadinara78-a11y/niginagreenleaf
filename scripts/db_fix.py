import sqlite3
import os

db_path = 'db.sqlite3'
if os.path.exists(db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Check if sku already exists
        cursor.execute("PRAGMA table_info(catalog_product)")
        columns = [c[1] for c in cursor.fetchall()]
        
        if 'sku' not in columns:
            print("Adding sku column...")
            cursor.execute("ALTER TABLE catalog_product ADD COLUMN sku varchar(50) NULL;")
        else:
            print("sku column already exists.")
            
        # Check if we need to update migration table
        cursor.execute("SELECT name FROM django_migrations WHERE app='catalog' AND name='0003_product_sku_and_descriptions_optional'")
        if not cursor.fetchone():
            print("Recording migration 0003 in django_migrations...")
            # We need to find the right syntax for inserting into django_migrations
            # It's usually (app, name, applied)
            import datetime
            now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")
            cursor.execute("INSERT INTO django_migrations (app, name, applied) VALUES ('catalog', '0003_product_sku_and_descriptions_optional', ?)", (now,))
        else:
            print("Migration 0003 already recorded.")
            
        conn.commit()
        conn.close()
        print("Success!")
    except Exception as e:
        print(f"Error: {e}")
else:
    print("db.sqlite3 not found.")
