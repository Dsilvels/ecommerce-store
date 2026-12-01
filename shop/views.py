from django.shortcuts import render, get_object_or_404
from .models import Category, Product
from cart.forms import CartAddProductForm


# Shows all the clothing items on my website
def product_list(request, category_slug=None):
    category = None

    # Gets all the clothing categories
    categories = Category.objects.all()

    # Only shows products that are available
    products = Product.objects.filter(available=True)

    # Shows products from the selected category
    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=category)

    # Sends the information to the shopping page
    return render(request, 'shop/product/list.html', {
        'category': category,
        'categories': categories,
        'products': products
    })


# Shows information about one clothing item
def product_detail(request, id, slug):

    # Finds the product the customer clicked on
    product = get_object_or_404(Product, id=id, slug=slug, available=True)

    # Creates the form for adding items to the cart
    cart_product_form = CartAddProductForm()

    # Displays the product and the cart form
    return render(request, 'shop/product/detail.html', {
        'product': product,
        'cart_product_form': cart_product_form
    })