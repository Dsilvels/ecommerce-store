from django.shortcuts import render, redirect
from django.db import transaction
from .models import OrderItem
from .forms import OrderCreateForm
from cart.cart import Cart


# Handles the customer's checkout
def order_create(request):
    cart = Cart(request)

    # Sends the customer back to the shop if the cart is empty
    if len(cart) == 0:
        return redirect('shop:product_list')

    # Gets the information entered by the customer
    if request.method == 'POST':
        form = OrderCreateForm(request.POST)

        # Checks if the information is valid
        if form.is_valid():

            # Makes sure the whole order is saved together
            with transaction.atomic():
                order = form.save()

                # Saves each item in the customer's order
                for item in cart:
                    OrderItem.objects.create(
                        order=order,
                        product=item['product'],
                        price=item['price'],
                        quantity=item['quantity']
                    )

            # Empties the cart after the order is placed
            cart.clear()

            # Shows the order confirmation page
            return render(request, 'orders/order/created.html', {
                'order': order
            })
    else:
        # Creates an empty checkout form
        form = OrderCreateForm()

    # Displays the checkout page
    return render(request, 'orders/order/create.html', {
        'cart': cart,
        'form': form
    })