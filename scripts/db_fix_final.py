import sqlite3
import os
import time

db_path = 'db.sqlite3'
if os.path.exists(db_path):
    for i in range(5):
        try:
            conn = sqlite3.connect(db_path, timeout=30)
            cursor = conn.cursor()
            
            # Check column
            cursor.execute("PRAGMA table_info(catalog_product)")
            columns = [c[1] for c in cursor.fetchall()]
            
            if 'sku' not in columns:
                print(f"Attempt {i+1}: Adding sku column...")
                cursor.execute("ALTER TABLE catalog_product ADD COLUMN sku varchar(50) NULL;")
                print("Column added!")
            else:
                print("sku column already exists.")
            
            # Record migrations
            # First ensure migrations table has the record to prevent django from trying again
            cursor.execute("SELECT name FROM django_migrations WHERE app='catalog' AND name='0003_product_sku_and_descriptions_optional'")
            if not cursor.fetchone():
                print("Inserting migration record 0003...")
                import datetime
                now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")
                cursor.execute("INSERT INTO django_migrations (app, name, applied) VALUES ('catalog', '0003_product_sku_and_descriptions_optional', ?)", (now,))
                print("Migration record inserted.")
            
            conn.commit()
            conn.close()
            print("Finished successfully.")
            break
        except sqlite3.OperationalError as e:
            if "database is locked" in str(e).lower():
                print(f"Database locked, retrying in 2 seconds... ({i+1}/5)")
                time.sleep(2)
            else:
                print(f"SQLite error: {e}")
                break
        except Exception as e:
            print(f"Unexpected error: {e}")
            break
else:
    print("Database not found!")
