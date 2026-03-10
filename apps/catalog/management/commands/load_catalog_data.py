from django.core.management.base import BaseCommand
from django.utils.text import slugify
from apps.catalog.models import Category, Product
from decimal import Decimal

class Command(BaseCommand):
    help = 'Loads synthetic data for Greenleaf catalog'

    def handle(self, *args, **kwargs):
        # Create Category
        category, created = Category.objects.get_or_create(
            name='Уходовая косметика',
            defaults={
                'slug': 'uhodovaya-kosmetika',
                'is_active': True,
                'order': 1
            }
        )
        if created:
            self.stdout.write(self.style.SUCCESS(f'Category "{category.name}" created'))

        # Product data from screenshot
        products_data = [
            {
                'name': 'Согревающая маска для глаз (для подростков)',
                'price': Decimal('483.00'),
                'old_price': Decimal('966.00'),
                'pv': Decimal('0.2'),
                'short_description': 'Приятное тепло для ваших глаз',
                'description': 'Инновационная согревающая маска, разработанная специально для подростков. Помогает снять напряжение после долгой учебы или работы за компьютером.'
            },
            {
                'name': 'Осветляющая увлажняющая вода',
                'price': Decimal('1816.00'),
                'old_price': Decimal('3622.00'),
                'pv': Decimal('6.0'),
                'short_description': 'Сияние и глубокое увлажнение',
                'description': 'Легкая увлажняющая вода с эффектом осветления. Выравнивает тон кожи и насыщает ее влагой на весь день.'
            },
            {
                'name': 'Зубная щетка с мягкой щетиной для защиты десен',
                'price': Decimal('266.00'),
                'old_price': Decimal('532.00'),
                'pv': Decimal('1.0'),
                'short_description': 'Бережный уход за полостью рта',
                'description': 'Специально разработанная мягкая щетина обеспечивает эффективную очистку, не травмируя нежные десны.'
            },
            {
                'name': 'Прозрачное и осветляющее тональное молочко для тела, 200 г',
                'price': Decimal('618.00'),
                'old_price': Decimal('1238.00'),
                'pv': Decimal('2.0'),
                'short_description': 'Безупречный тон кожи тела',
                'description': 'Легкое тональное молочко придает коже ровный оттенок и здоровое сияние, одновременно увлажняя ее.'
            },
            {
                'name': 'Детская зубная щетка с густой тонкой нежной щетиной',
                'price': Decimal('324.00'),
                'old_price': Decimal('648.00'),
                'pv': Decimal('1.5'),
                'short_description': 'Идеально для первого приучения к гигиене',
                'description': 'Ультрамягкая густая щетина идеально подходит для чувствительных детских зубов и десен.'
            },
            {
                'name': 'Увлажняющая эмульсия SEALUXE, 75 мл',
                'price': Decimal('421.00'),
                'old_price': Decimal('842.00'),
                'pv': Decimal('1.0'),
                'short_description': 'Базовый уход для лица',
                'description': 'Эмульсия SEALUXE глубоко проникает в слои эпидермиса, обеспечивая длительное увлажнение и комфорт.'
            },
            {
                'name': 'Успокаивающий лосьон с семенами коикса SEALUXE, 500 мл',
                'price': Decimal('471.00'),
                'old_price': Decimal('942.00'),
                'pv': Decimal('1.5'),
                'short_description': 'Успокоение для раздраженной кожи',
                'description': 'Большой объем лосьона с экстрактом семян коикса идеально подходит для ежедневного успокоения и восстановления кожи.'
            },
            {
                'name': 'Фильтр для мойки',
                'price': Decimal('229.00'),
                'old_price': Decimal('468.00'),
                'pv': Decimal('0.1'),
                'short_description': 'Чистота вашей кухни',
                'description': 'Практичный и долговечный фильтр для мойки, предотвращающий засоры труб.'
            },
        ]

        for i, item in enumerate(products_data, 1):
            # Fallback slug for Russian text
            slug = slugify(item['name'])
            if not slug:
                # Simple fallback: use index and part of name in hex or just index
                slug = f"product-{i}"
            
            product, created = Product.objects.get_or_create(
                name=item['name'],
                category=category,
                defaults={
                    'slug': slug,
                    'description': item['description'],
                    'short_description': item['short_description'],
                    'price': item['price'],
                    'old_price': item['old_price'],
                    'pv': item['pv'],
                    'stock': 100,
                    'is_active': True,
                    'is_featured': True if item['pv'] > 1.5 else False
                }
            )

            if created:
                self.stdout.write(self.style.SUCCESS(f'Product "{product.name}" created'))
            else:
                self.stdout.write(self.style.WARNING(f'Product "{product.name}" already exists'))

        self.stdout.write(self.style.SUCCESS('Successfully loaded synthetic data'))
