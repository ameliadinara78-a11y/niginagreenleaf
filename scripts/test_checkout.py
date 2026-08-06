import os
os.environ["DB_TYPE"] = "sqlite"
os.environ["DEBUG"] = "True"

import django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

import traceback
from django.test import Client, RequestFactory
from django.contrib.sessions.backends.db import SessionStore
from apps.cart.cart import Cart
from apps.catalog.models import Product

# Get a real product to add to cart
try:
    product = Product.objects.first()
    if not product:
        print("ERROR: No products in database!")
        exit(1)
    print(f"Using product: {product.name}, price={product.price}, pv={product.pv}")
except Exception as e:
    print(f"ERROR getting product: {e}")
    traceback.print_exc()
    exit(1)

# Create test client and set up session with a cart item
c = Client(SERVER_NAME='127.0.0.1')

# First, add item to cart
try:
    resp = c.post(f'/cart/add/{product.id}/', {'quantity': 1, 'override': 'False'}, 
                  HTTP_HX_REQUEST='true')
    print(f"Cart add status: {resp.status_code}")
except Exception as e:
    print(f"Cart add error: {e}")
    traceback.print_exc()

# Now check GET /checkout/
print("\n--- Testing GET /checkout/ ---")
try:
    resp = c.get('/checkout/', HTTP_HX_REQUEST='true')
    print(f"GET status: {resp.status_code}")
    if resp.status_code != 200:
        print("Response content (first 2000 chars):", resp.content[:2000].decode('utf-8', errors='replace'))
except Exception as e:
    print(f"GET /checkout/ error: {e}")
    traceback.print_exc()

# Now test POST /checkout/
print("\n--- Testing POST /checkout/ ---")
post_data = {
    'first_name': 'Тест',
    'last_name': 'Тестов',
    'phone': '+79001234567',
    'email': 'test@example.com',
    'ru_number': '123456',
    'ru_prefix': 'RU',
    'delivery_method': 'pickup',
    'agreement_personal_data': 'on',
    'agreement_data_correct': 'on',
}
try:
    resp = c.post('/checkout/', post_data, HTTP_HX_REQUEST='true')
    print(f"POST status: {resp.status_code}")
    if resp.status_code != 200:
        print("Response content (first 3000 chars):")
        print(resp.content[:3000].decode('utf-8', errors='replace'))
    else:
        print("POST checkout OK!")
except Exception as e:
    print(f"POST /checkout/ error: {e}")
    traceback.print_exc()
