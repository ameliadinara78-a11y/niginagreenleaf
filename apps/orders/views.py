from django.shortcuts import render, redirect
from django.urls import reverse
from .models import OrderItem, Order
from .forms import OrderCreateForm
from apps.cart.cart import Cart
from apps.catalog.models import Product
from django.contrib import messages
from django.db import transaction
from django.db.models import F, Value
from django.db.models.functions import Greatest
import logging

logger = logging.getLogger(__name__)

def order_create(request):
    cart = Cart(request)
    if len(cart) == 0:
        if getattr(request, 'htmx', False):
            # If cart is empty, redirect back to list via HTMX
            response = render(request, 'catalog/partials/product_list_content.html', {'products': []}) # Simplified
            response['HX-Redirect'] = reverse('catalog:product_list')
            return response
        return redirect('catalog:product_list')
    
    if request.method == 'POST':
        form = OrderCreateForm(request.POST)
        if form.is_valid():
            try:
                with transaction.atomic():
                    order = form.save(commit=False)
                    order.total_price = cart.get_total_price()
                    order.total_pv = cart.get_total_pv()
                    ru_prefix = form.cleaned_data.get('ru_prefix', 'RU')
                    order.ru_number = f"{ru_prefix} {order.ru_number}"
                    order.save()
                    for item in cart:
                        product = item['product']
                        OrderItem.objects.create(
                            order=order,
                            product=product,
                            price=item['price'],
                            pv=item['pv'],
                            quantity=item['quantity']
                        )
                        # Decrease stock, never below 0 (PostgreSQL PositiveIntegerField CHECK constraint)
                        Product.objects.filter(id=product.id).update(
                            stock=Greatest(F('stock') - item['quantity'], Value(0))
                        )
                    cart.clear()
            except Exception as e:
                logger.exception("Error creating order: %s", e)
                messages.error(request, f'Ошибка при оформлении заказа: {e}')
                is_htmx = getattr(request, 'htmx', False)
                context = {'cart': cart, 'form': form, 'is_htmx': is_htmx}
                return render(request, 'orders/checkout.html', context)
            
            # Send confirmation email (MUST NOT raise - catches even SystemExit from Gunicorn timeout)
            try:
                from .emails import send_order_confirmation_email, send_admin_order_notification
                send_order_confirmation_email(order)
                send_admin_order_notification(order)
            except BaseException as e:
                logger.exception("Error sending order notification emails: %s", e)
            
            context = {'order': order, 'is_htmx': getattr(request, 'htmx', False)}
            if context['is_htmx']:
                return render(request, 'orders/order_success.html', context)
            return render(request, 'orders/order_success.html', context)
        else:
             for error in form.errors.values():
                messages.error(request, error)
    else:
        form = OrderCreateForm()
    
    is_htmx = getattr(request, 'htmx', False)
    context = {
        'cart': cart,
        'form': form,
        'is_htmx': is_htmx
    }
    
    if is_htmx:
        # Return partial
        return render(request, 'orders/checkout.html', context)
    
    # Return full page
    # Since checkout.html no longer extends base, we need a way to return full page.
    # Let's wrap it back in checkout.html with extends or use conditional.
    return render(request, 'orders/checkout.html', context)
