from django.contrib import admin
from .models import Order, OrderItem


# Shows the items inside each order
class OrderItemInline(admin.TabularInline):
    model = OrderItem
    raw_id_fields = ['product']


# Allows me to manage customer orders
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):

    # Shows the customer's order information
    list_display = [
        'id', 'first_name', 'last_name', 'email',
        'address', 'postal_code', 'city', 'paid', 'created'
    ]

    # Lets me filter orders by payment status and date
    list_filter = ['paid', 'created']

    # Shows the products inside each order
    inlines = [OrderItemInline]