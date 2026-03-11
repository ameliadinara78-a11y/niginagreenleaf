from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name='Название категории')
    slug = models.SlugField(unique=True, verbose_name='URL-идентификатор')
    image = models.ImageField(upload_to='categories/', blank=True, null=True, verbose_name='Изображение')
    is_active = models.BooleanField(default=True, verbose_name='Видимость в каталоге')
    order = models.PositiveIntegerField(default=0, verbose_name='Порядок отображения')

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'
        ordering = ['order', 'name']

    def __str__(self):
        return self.name

class Product(models.Model):
    category = models.ForeignKey(Category, related_name='products', on_delete=models.CASCADE, verbose_name='Категория')
    name = models.CharField(max_length=200, verbose_name='Название товара')
    slug = models.SlugField(unique=True, verbose_name='URL-идентификатор')
    sku = models.CharField(max_length=50, blank=True, null=True, verbose_name='Артикул')
    description = models.TextField(blank=True, null=True, verbose_name='Полное описание')
    short_description = models.CharField(max_length=300, blank=True, null=True, verbose_name='Краткое описание')
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Цена')
    old_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True, verbose_name='Старая цена')
    pv = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name='PV')
    image = models.ImageField(upload_to='products/', verbose_name='Главное изображение')
    stock = models.PositiveIntegerField(default=0, verbose_name='Остаток на складе')
    is_active = models.BooleanField(default=True, verbose_name='Публикация товара')
    is_featured = models.BooleanField(default=False, verbose_name='Показывать на главной')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата добавления')

    class Meta:
        verbose_name = 'Товар'
        verbose_name_plural = 'Товары'
        ordering = ['-created_at']

    def __str__(self):
        return self.name
