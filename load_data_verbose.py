import os
import django
import sys

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from apps.catalog.models import Category, Product
from django.utils.text import slugify

print("Starting verbose data load...")

try:
    # 1. Create Category
    category_name = 'Уходовая косметика'
    category_slug = 'uhodovaya-kosmetika'
    category, created = Category.objects.get_or_create(
        name=category_name,
        defaults={'slug': category_slug}
    )
    print(f"Category: {category_name}, Created: {created}, Slug: {category.slug}")

    # 2. Products Data
    products_data = [
        {
            'name': 'Согревающая маска для глаз (с ароматом лаванды)',
            'description': 'Расслабляющая маска, которая согревает глаза и дарит приятный аромат лаванды.',
            'short_description': 'Расслабляющая согревающая маска.',
            'price': 450.00,
            'old_price': 550.00,
            'pv': 1.8,
        },
        {
            'name': 'Мягкий очищающий гель для умывания',
            'description': 'Гель для бережного очищения кожи лица.',
            'short_description': 'Мягкое очищение для лица.',
            'price': 850.00,
            'pv': 3.5,
        },
        {
            'name': 'Увлажняющий крем с гиалуроновой кислотой',
            'description': 'Глубокое увлажнение для всех типов кожи.',
            'short_description': 'Крем для глубокого увлажнения.',
            'price': 1200.00,
            'pv': 5.0,
        },
        {
            'name': 'Питательная сыворотка с витамином С',
            'description': 'Сыворотка для сияния и выравнивания тона кожи.',
            'short_description': 'Сыворотка для сияния.',
            'price': 1500.00,
            'pv': 6.2,
        },
        {
            'name': 'Успокаивающий тоник для лица',
            'description': 'Тоник для снятия раздражения и подготовки кожи к уходу.',
            'short_description': 'Успокаивающий тоник.',
            'price': 600.00,
            'pv': 2.5,
        },
        {
            'name': 'Восстанавливающая ночная маска',
            'description': 'Маска для интенсивного восстановления кожи во время сна.',
            'short_description': 'Ночной уход для лица.',
            'price': 1100.00,
            'pv': 4.5,
        },
        {
            'name': 'Солнцезащитный крем SPF 50',
            'description': 'Надежная защита от UVA и UVB лучей.',
            'short_description': 'Защита от солнца.',
            'price': 950.00,
            'pv': 4.0,
        },
        {
            'name': 'Масло для лица с экстрактом розы',
            'description': 'Роскошное масло для питания и смягчения кожи.',
            'short_description': 'Питательное масло.',
            'price': 1800.00,
            'pv': 7.5,
        }
    ]

    for i, item in enumerate(products_data, 1):
        slug = slugify(item['name'])
        if not slug:
            slug = f"product-{i}"
            
        product, created = Product.objects.get_or_create(
            name=item['name'],
            category=category,
            defaults={
                'slug': slug,
                'description': item['description'],
                'short_description': item['short_description'],
                'price': item['price'],
                'pv': item['pv'],
                'stock': 100,
                'is_active': True,
            }
        )
        print(f"Product {i}: {item['name']}, Created: {created}, Slug: {slug}")

    print(f"Final Count - Categories: {Category.objects.count()}, Products: {Product.objects.count()}")

except Exception as e:
    print(f"ERROR: {str(e)}")
    sys.exit(1)
