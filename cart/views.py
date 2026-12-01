from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from shop.models import Product
from .cart import Cart
from .forms import CartAddProductForm


# Adds items to the shopping cart
@require_POST
def cart_add(request, product_id):
    cart = Cart(request)

    # Finds the product the customer selected
    product = get_object_or_404(Product, id=product_id)
    form = CartAddProductForm(request.POST)

    # Checks if the form is filled out correctly
    if form.is_valid():
        cd = form.cleaned_data
        cart.add(
            product=product,
            quantity=cd['quantity'],
            override_quantity=cd['override']
        )

    # Takes the customer to their cart
    return redirect('cart:cart_detail')


# Removes an item from the shopping cart
@require_POST
def cart_remove(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)

    # Takes the customer back to their cart
    return redirect('cart:cart_detail')


# Shows everything in the customer's cart
def cart_detail(request):
    cart = Cart(request)
    items = list(cart)

    # Lets customers change the quantity of each item
    for item in items:
        item['update_quantity_form'] = CartAddProductForm(
            initial={
                'quantity': item['quantity'],
                'override': True
            }
        )

    # Displays the shopping cart page
    return render(request, 'cart/detail.html', {
        'cart': cart,
        'items': items
    })