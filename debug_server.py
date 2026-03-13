import os
import sys

# Set settings module
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

import django
django.setup()

from django.db import connection
from django.core.management import call_command
from django.db.migrations.executor import MigrationExecutor

def check():
    print("Checking Database Connection...")
    try:
        connection.ensure_connection()
        print("Database Connection: OK")
    except Exception as e:
        print(f"Database Connection: FAILED ({e})")
        return

    print("\nChecking Tables...")
    try:
        cursor = connection.cursor()
        cursor.execute("SELECT count(*) FROM django_migrations")
        count = cursor.fetchone()[0]
        print(f"Migrations table found. Total migrations record: {count}")
    except Exception as e:
        print(f"Error checking tables (maybe migrations not run?): {e}")

    print("\nUnapplied Migrations:")
    try:
        executor = MigrationExecutor(connection)
        plan = executor.migration_plan(executor.loader.graph.leaf_nodes())
        if not plan:
            print("All migrations are applied.")
        for migration, backwards in plan:
            print(f"Missing: {migration}")
    except Exception as e:
        print(f"Error checking migration plan: {e}")

if __name__ == "__main__":
    check()
