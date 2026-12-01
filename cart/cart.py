from decimal import Decimal
from django.conf import settings
from shop.models import Product


# Creates the shopping cart
class Cart:

    # Gets the customer's cart from the session
    def __init__(self, request):
        self.session = request.session
        cart = self.session.get(settings.CART_SESSION_ID)

        # Creates an empty cart if there isn't one
        if cart is None:
            cart = self.session[settings.CART_SESSION_ID] = {}

        self.cart = cart

    # Adds a product to the cart
    def add(self, product, quantity=1, override_quantity=False):
        product_id = str(product.id)

        # Adds the product if it isn't already in the cart
        if product_id not in self.cart:
            self.cart[product_id] = {
                'quantity': 0,
                'price': str(product.price)
            }

        # Changes or adds to the product quantity
        if override_quantity:
            self.cart[product_id]['quantity'] = quantity
        else:
            self.cart[product_id]['quantity'] += quantity

        self.save()

    # Tells Django the cart has changed
    def save(self):
        self.session.modified = True

    # Removes a product from the cart
    def remove(self, product):
        product_id = str(product.id)

        if product_id in self.cart:
            del self.cart[product_id]
            self.save()

    # Goes through all the products in the cart
    def __iter__(self):
        product_ids = self.cart.keys()
        products = Product.objects.filter(id__in=product_ids)

        # Gets the product information and calculates its total
        for product in products:
            item = self.cart[str(product.id)].copy()
            item['product'] = product
            item['price'] = Decimal(item['price'])
            item['total_price'] = item['price'] * item['quantity']
            yield item

    # Counts how many items are in the cart
    def __len__(self):
        return sum(item['quantity'] for item in self.cart.values())

    # Calculates the total price of everything in the cart
    def get_total_price(self):
        return sum(
            Decimal(item['price']) * item['quantity']
            for item in self.cart.values()
        )

    # Clears the cart after checkout
    def clear(self):
        self.session.pop(settings.CART_SESSION_ID, None)
        self.save()