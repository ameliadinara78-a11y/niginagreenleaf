from django.shortcuts import render, get_object_or_404
from django.views.decorators.http import require_POST
from django.http import HttpResponse
from django.contrib import messages
from django.template.loader import render_to_string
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
    
    if quantity < 0:
        messages.success(request, f'Убрано из корзины: {product.name}')
    else:
        messages.success(request, f'Добавлено в корзину: {product.name}')
    
    if is_htmx(request):
        context = {'product': product, 'cart': cart, 'is_htmx': True}
        
        # Product buttons HTML
        product_buttons_html = render_to_string('catalog/partials/product_card_buttons.html', context, request=request)
        
        # Determine if we should send it as OOB or main
        target = request.headers.get('HX-Target')
        
        if target == 'cart-content':
            # Request from modal: main = updated cart content, OOB = updated product card
            context.update({'is_oob': True})
            product_buttons_oob = render_to_string('catalog/partials/product_card_buttons.html', context, request=request)
            context.update({'is_oob': False})
            cart_content_html = render_to_string('cart/partials/cart_content.html', context, request=request)
            response = HttpResponse(cart_content_html + product_buttons_oob)
        else:
            # Request from product list: main = updated product buttons, OOB = updated cart content
            cart_oob = render_to_string('cart/partials/cart_content_oob.html', context, request=request)
            response = HttpResponse(product_buttons_html + cart_oob)
            
        response['HX-Trigger'] = json.dumps({
            "cartUpdated": {
                "totalPrice": float(cart.get_total_price()),
                "totalPv": float(cart.get_total_pv())
            }
        })
        return response
    
    return cart_detail(request)

@require_POST
def cart_remove(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)
    messages.success(request, f'Удалено из корзины: {product.name}')
    
    if is_htmx(request):
        context = {'product': product, 'cart': cart, 'is_htmx': True}
        
        # Product buttons HTML (will show "В КОРЗИНУ" because product is removed)
        product_buttons_html = render_to_string('catalog/partials/product_card_buttons.html', context, request=request)
        
        target = request.headers.get('HX-Target')
        
        if target == 'cart-content':
            context.update({'is_oob': True})
            product_buttons_oob = render_to_string('catalog/partials/product_card_buttons.html', context, request=request)
            context.update({'is_oob': False})
            cart_content_html = render_to_string('cart/partials/cart_content.html', context, request=request)
            response = HttpResponse(cart_content_html + product_buttons_oob)
        else:
            cart_oob = render_to_string('cart/partials/cart_content_oob.html', context, request=request)
            response = HttpResponse(product_buttons_html + cart_oob)
            
        response['HX-Trigger'] = json.dumps({
            "cartUpdated": {
                "totalPrice": float(cart.get_total_price()),
                "totalPv": float(cart.get_total_pv())
            }
        })
        return response
    
    return cart_detail(request)

def cart_update_header(request):
    cart = Cart(request)
    return render(request, 'cart/partials/header_cart_status.html', {'cart': cart})
