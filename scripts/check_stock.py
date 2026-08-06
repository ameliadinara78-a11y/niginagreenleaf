import os
os.environ["DB_TYPE"] = "sqlite"
import django
os.environ["DJANGO_SETTINGS_MODULE"] = "config.settings"
django.setup()

from django.db import connection
cursor = connection.cursor()
cursor.execute("SELECT sql FROM sqlite_master WHERE type='table' AND name='catalog_product'")
row = cursor.fetchone()
if row:
    print("Schema:")
    print(row[0])

# Check stock value of first product
from apps.catalog.models import Product
p = Product.objects.first()
if p:
    print(f"\nProduct: {p.name}, stock={p.stock}")
