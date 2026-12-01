from .cart import Cart


# Makes the shopping cart available on every template
def cart(request):
    return {'cart': Cart(request)}