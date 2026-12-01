from decimal import Decimal
from django.test import TestCase
from django.urls import reverse
from .models import Category, Product


# Tests to make sure my shop works correctly
class ShopTests(TestCase):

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
            price=Decimal('25.00'),
            available=True
        )

    # Checks if the category name is correct
    def test_category_str(self):
        self.assertEqual(str(self.category), 'Tops')

    # Checks if the category link is correct
    def test_category_url(self):
        self.assertEqual(
            self.category.get_absolute_url(),
            reverse('shop:product_list_by_category',
                    args=[self.category.slug])
        )

    # Checks if the product name is correct
    def test_product_str(self):
        self.assertEqual(str(self.product), 'Pink Sweatshirt')

    # Checks if the product price is correct
    def test_product_price(self):
        self.assertEqual(self.product.price, Decimal('25.00'))

    # Makes sure the shopping page loads correctly
    def test_product_list(self):
        response = self.client.get(reverse('shop:product_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Pink Sweatshirt')
        self.assertTemplateUsed(response, 'shop/product/list.html')

    # Makes sure the individual product page works
    def test_product_detail(self):
        response = self.client.get(self.product.get_absolute_url())
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Pink Sweatshirt')

    # Makes sure customers can shop by category
    def test_category_filter(self):
        response = self.client.get(self.category.get_absolute_url())
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Pink Sweatshirt')