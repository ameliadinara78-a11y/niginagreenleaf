from django.shortcuts import render, get_object_or_404
from django.views.decorators.http import require_POST
from django.http import HttpResponse
from django.contrib import messages
from apps.catalog.models import Product
from .cart import Cart
import json

def is_htmx(request):
    return getattr(request, 'htmx', False)

def cart_detail(request):
    cart = Cart(request)
    context = {'cart': cart, 'is_htmx': is_htmx(request)}
    if is_htmx(request):
        return render(request, 'cart/partials/cart_content.html', context)
    return render(request, 'cart/detail.html', context)

@require_POST
def cart_add(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    try:
        quantity = int(request.POST.get('quantity', 1))
    except (ValueError, TypeError):
        quantity = 1
        
    override = request.POST.get('override', False)
    cart.add(product=product, quantity=quantity, override_quantity=override)
    messages.success(request, f'Добавлено в корзину: {product.name}')
    
    if is_htmx(request):
        partial_product_id = request.POST.get('partial_product_id')
        if partial_product_id:
            try:
                partial_product = Product.objects.get(id=partial_product_id)
                context = {'product': partial_product, 'cart': cart, 'is_htmx': True}
                # Render buttons and also trigger OOB update for cart content
                response_html = render(request, 'catalog/partials/product_card_buttons.html', context).content.decode('utf-8')
                cart_html = render(request, 'cart/partials/cart_content_oob.html', context).content.decode('utf-8')
                return HttpResponse(response_html + cart_html)
            except Product.DoesNotExist:
                pass

        context = {'cart': cart, 'is_htmx': True}
        return render(request, 'cart/partials/cart_content.html', context)
    
    return cart_detail(request)

@require_POST
def cart_remove(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)
    messages.success(request, f'Удалено из корзины: {product.name}')
    
    if is_htmx(request):
        partial_product_id = request.POST.get('partial_product_id')
        if partial_product_id:
            try:
                partial_product = Product.objects.get(id=partial_product_id)
                context = {'product': partial_product, 'cart': cart, 'is_htmx': True}
                # Render buttons and also trigger OOB update for cart content
                response_html = render(request, 'catalog/partials/product_card_buttons.html', context).content.decode('utf-8')
                cart_html = render(request, 'cart/partials/cart_content_oob.html', context).content.decode('utf-8')
                return HttpResponse(response_html + cart_html)
            except Product.DoesNotExist:
                pass

        context = {'cart': cart, 'is_htmx': True}
        return render(request, 'cart/partials/cart_content.html', context)
    
    return cart_detail(request)

def cart_update_header(request):
    cart = Cart(request)
    return render(request, 'cart/partials/header_cart_status.html', {'cart': cart})
