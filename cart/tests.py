from decimal import Decimal
from django.test import TestCase
from django.urls import reverse
from shop.models import Category, Product


# Tests to make sure my shopping cart works
class CartTests(TestCase):

    # Creates a category and product for testing
    def setUp(self):
        self.category = Category.objects.create(
            name='Tops',
            slug='tops'
        )

        self.product = Product.objects.create(
            category=self.category,
            name='Pink Sweatshirt',
            slug='pink-sweatshirt',
            price=Decimal('25.00')
        )

    # Tests adding products to the cart
    def test_add_product(self):
        self.client.post(
            reverse('cart:cart_add', args=[self.product.id]),
            {'quantity': 2, 'override': False}
        )

        response = self.client.get(reverse('cart:cart_detail'))

        # Checks the product name, quantity, and total price
        self.assertContains(response, 'Pink Sweatshirt')
        self.assertEqual(len(response.context['cart']), 2)
        self.assertEqual(
            response.context['cart'].get_total_price(),
            Decimal('50.00')
        )

    # Tests changing the number of items in the cart
    def test_update_quantity(self):
        url = reverse('cart:cart_add', args=[self.product.id])

        self.client.post(url, {'quantity': 2, 'override': False})
        self.client.post(url, {'quantity': 3, 'override': True})

        response = self.client.get(reverse('cart:cart_detail'))

        # Makes sure the quantity changed to 3
        self.assertEqual(len(response.context['cart']), 3)

    # Tests removing a product from the cart
    def test_remove_product(self):
        self.client.post(
            reverse('cart:cart_add', args=[self.product.id]),
            {'quantity': 1, 'override': False}
        )

        self.client.post(
            reverse('cart:cart_remove', args=[self.product.id])
        )

        response = self.client.get(reverse('cart:cart_detail'))

        # Makes sure the cart is empty
        self.assertEqual(len(response.context['cart']), 0)