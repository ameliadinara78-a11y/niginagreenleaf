from decimal import Decimal
from django.conf import settings
from apps.catalog.models import Product

class Cart:
    def __init__(self, request):
        """
        Initialize the cart.
        """
        self.session = request.session
        cart = self.session.get(settings.CART_SESSION_ID)
        if not cart:
            # save an empty cart in the session
            cart = self.session[settings.CART_SESSION_ID] = {}
        self.cart = cart

    def add(self, product, quantity=1, override_quantity=False):
        """
        Add a product to the cart or update its quantity.
        """
        product_id = str(product.id)
        if product_id not in self.cart:
            self.cart[product_id] = {
                'quantity': 0, 
                'price': str(product.price), 
                'pv': str(product.pv)
            }
        
        if override_quantity:
            self.cart[product_id]['quantity'] = quantity
        else:
            self.cart[product_id]['quantity'] += quantity
            
        # Ensure quantity doesn't go below 1
        if self.cart[product_id]['quantity'] < 1:
            self.remove(product)
        else:
            # Keep ensuring price/pv are strings (in case they were corrupted)
            self.cart[product_id]['price'] = str(product.price)
            self.cart[product_id]['pv'] = str(product.pv)
            self.save()

    def save(self):
        # Update session cart
        self.session[settings.CART_SESSION_ID] = self.cart
        # mark the session as "modified" to make sure it gets saved
        self.session.modified = True

    def remove(self, product):
        """
        Remove a product from the cart.
        """
        product_id = str(product.id)
        if product_id in self.cart:
            del self.cart[product_id]
            self.save()

    def __iter__(self):
        """
        Iterate over the items in the cart and get the products from the database.
        """
        product_ids = self.cart.keys()
        # get the product objects
        products = Product.objects.filter(id__in=product_ids)
        
        # Create a mapping for easy access
        product_map = {str(p.id): p for p in products}

        for product_id, item in self.cart.items():
            if product_id in product_map:
                # IMPORTANT: Create a COPY to avoid adding Decimals to the session-stored dict
                display_item = item.copy()
                display_item['product'] = product_map[product_id]
                display_item['price'] = Decimal(display_item['price'])
                display_item['pv'] = Decimal(display_item['pv'])
                display_item['total_price'] = display_item['price'] * display_item['quantity']
                display_item['total_pv'] = display_item['pv'] * display_item['quantity']
                yield display_item

    def __len__(self):
        """
        Count all items in the cart.
        """
        return sum(item['quantity'] for item in self.cart.values())

    def get_total_price(self):
        return sum(Decimal(item['price']) * item['quantity'] for item in self.cart.values())

    def get_total_pv(self):
        return sum(Decimal(item['pv']) * item['quantity'] for item in self.cart.values())

    def clear(self):
        # remove cart from session
        if settings.CART_SESSION_ID in self.session:
            del self.session[settings.CART_SESSION_ID]
            self.session.modified = True
