from django.urls import path
from . import views

# Name of my orders app
app_name = 'orders'

# Takes the customer to the checkout page
urlpatterns = [
    path('create/', views.order_create, name='order_create'),
]