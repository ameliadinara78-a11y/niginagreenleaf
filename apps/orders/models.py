from django.db import models
from apps.catalog.models import Product

class Order(models.Model):
    DELIVERY_CHOICES = [
        ('pickup', 'Самовывоз'),
        ('cdek', 'СДЭК'),
        ('yandex', 'Яндекс'),
        ('ozon', 'ОЗОН'),
        ('5post', '5post (Пятерочка)'),
    ]
    
    first_name = models.CharField(max_length=100, verbose_name='Имя партнера')
    last_name = models.CharField(max_length=100, verbose_name='Фамилия партнера')
    phone = models.CharField(max_length=20, verbose_name='Номер телефона')
    email = models.EmailField(verbose_name='Email')
    ru_number = models.CharField(max_length=50, verbose_name='Номер РУ')
    
    delivery_method = models.CharField(max_length=20, choices=DELIVERY_CHOICES, default='pickup', verbose_name='Способ доставки')
    
    # Address fields for delivery
    region_city = models.CharField(max_length=255, blank=True, null=True, verbose_name='Регион/Район')
    pvz_city = models.CharField(max_length=255, blank=True, null=True, verbose_name='Город ПВЗ')
    pvz_street = models.CharField(max_length=255, blank=True, null=True, verbose_name='Улица ПВЗ')
    pvz_house = models.CharField(max_length=50, blank=True, null=True, verbose_name='Дом ПВЗ')
    
    comment = models.TextField(blank=True, null=True, verbose_name='Комментарий')
    
    total_price = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    total_pv = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    paid = models.BooleanField(default=False)

    class Meta:
        verbose_name = 'Заказ'
        verbose_name_plural = 'Заказы'
        ordering = ['-created_at']

    def __str__(self):
        return f'Заказ {self.id} от {self.first_name} {self.last_name}'

class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name='items', on_delete=models.CASCADE)
    product = models.ForeignKey(Product, related_name='order_items', on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    pv = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f'Item {self.id}'

    def get_cost(self):
        return self.price * self.quantity
    
    def get_pv_cost(self):
        return self.pv * self.quantity
