from django.contrib import admin
from .models import Order, OrderItem

from django.utils.safestring import mark_safe

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    raw_id_fields = ['product']
    extra = 0
    fields = ['product', 'product_image', 'price', 'pv', 'quantity']
    readonly_fields = ['product_image']

    @admin.display(description='Фото')
    def product_image(self, instance):
        if instance.product and instance.product.image:
            return mark_safe(f'<img src="{instance.product.image.url}" style="width: 50px; height: 50px; object-fit: cover; border-radius: 4px;" />')
        return 'Нет фото'

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'first_name', 'last_name', 'phone', 'email', 'delivery_method', 'total_price', 'total_pv', 'paid', 'created_at']
    list_filter = ['paid', 'created_at', 'updated_at', 'delivery_method']
    search_fields = ['first_name', 'last_name', 'phone', 'email', 'ru_number', 'comment']
    inlines = [OrderItemInline]
    readonly_fields = ['created_at', 'updated_at', 'total_price', 'total_pv']
    
    fieldsets = (
        ('Контактная информация', {
            'fields': ('first_name', 'last_name', 'phone', 'email', 'ru_number')
        }),
        ('Доставка', {
            'fields': ('delivery_method', 'region_city', 'pvz_city', 'pvz_street', 'pvz_house')
        }),
        ('Детали заказа', {
            'fields': ('comment', 'paid', 'total_price', 'total_pv', 'created_at', 'updated_at')
        }),
    )

