from django.urls import path
from . import views

# Name of my cart app
app_name = 'cart'

# Links for the shopping cart
urlpatterns = [

    # Shows the shopping cart
    path('', views.cart_detail, name='cart_detail'),

    # Adds a product to the cart
    path('add/<int:product_id>/', views.cart_add, name='cart_add'),

    # Removes a product from the cart
    path('remove/<int:product_id>/', views.cart_remove, name='cart_remove'),
]