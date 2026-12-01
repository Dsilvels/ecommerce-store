from django.db import models
from shop.models import Product


# Stores the customer's order information
class Order(models.Model):

    # Stores the customer's name and email
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField()

    # Stores the customer's shipping information
    address = models.CharField(max_length=250)
    postal_code = models.CharField(max_length=20)
    city = models.CharField(max_length=100)

    # Saves when the order was placed
    created = models.DateTimeField(auto_now_add=True)

    # Marks the order as paid for my fake checkout
    paid = models.BooleanField(default=True)

    # Shows the newest orders first
    class Meta:
        ordering = ['-created']

    # Shows the order number
    def __str__(self):
        return f'Order {self.id}'

    # Calculates the total cost of the order
    def get_total_cost(self):
        return sum(item.get_cost() for item in self.items.all())


# Stores each item in the customer's order
class OrderItem(models.Model):

    # Connects the item to an order
    order = models.ForeignKey(
        Order,
        related_name='items',
        on_delete=models.CASCADE
    )

    # Connects the item to a product
    product = models.ForeignKey(
        Product,
        related_name='order_items',
        on_delete=models.CASCADE
    )

    # Stores the price and quantity
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField(default=1)

    # Shows the item's ID
    def __str__(self):
        return str(self.id)

    # Multiplies the price by the quantity
    def get_cost(self):
        return self.price * self.quantity