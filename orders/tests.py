from decimal import Decimal
from django.test import TestCase
from django.urls import reverse
from shop.models import Category, Product
from .models import Order, OrderItem


# Tests to make sure checkout works
class OrderTests(TestCase):

    # Creates a category and product for testing
    def setUp(self):
        self.category = Category.objects.create(
            name='Dresses',
            slug='dresses'
        )

        self.product = Product.objects.create(
            category=self.category,
            name='Pink Dress',
            slug='pink-dress',
            price=Decimal('30.00')
        )

        # Adds two dresses to the cart
        self.client.post(
            reverse('cart:cart_add', args=[self.product.id]),
            {'quantity': 2, 'override': False}
        )

    # Makes sure the checkout page loads
    def test_checkout_page(self):
        response = self.client.get(
            reverse('orders:order_create')
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Pink Dress')

    # Tests placing an order using fake customer information
    def test_create_order(self):
        response = self.client.post(
            reverse('orders:order_create'),
            {
                'first_name': 'Jane',
                'last_name': 'Smith',
                'email': 'jane@example.com',
                'address': '123 Main Street',
                'postal_code': '68467',
                'city': 'York'
            }
        )

        # Makes sure the order and order item were saved
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Order.objects.count(), 1)
        self.assertEqual(OrderItem.objects.count(), 1)

        order = Order.objects.first()

        # Checks the payment status and total price
        self.assertTrue(order.paid)
        self.assertEqual(
            order.get_total_cost(),
            Decimal('60.00')
        )

        # Makes sure the order has two dresses
        item = OrderItem.objects.first()
        self.assertEqual(item.quantity, 2)

        response = self.client.get(
            reverse('cart:cart_detail')
        )

        # Makes sure the cart is empty after checkout
        self.assertEqual(len(response.context['cart']), 0)