from django.db import models
from django.urls import reverse


# Creates categories for my clothing items
class Category(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)

    # Puts categories in alphabetical order
    class Meta:
        ordering = ['name']
        indexes = [
            models.Index(fields=['name']),
        ]
        verbose_name = 'category'
        verbose_name_plural = 'categories'

    # Shows the category name
    def __str__(self):
        return self.name

    # Creates a link to each category
    def get_absolute_url(self):
        return reverse(
            'shop:product_list_by_category',
            args=[self.slug]
        )


# Stores information about my clothing products
class Product(models.Model):

    # Connects each product to a category
    category = models.ForeignKey(
        Category,
        related_name='products',
        on_delete=models.CASCADE
    )

    # Stores the product name and URL name
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200)

    # Stores the product picture
    image = models.ImageField(
        upload_to='products/%Y/%m/%d',
        blank=True
    )

    # Stores the description and price
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    # Checks if the product is available
    available = models.BooleanField(default=True)

    # Keeps track of when products are added or updated
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    # Sorts products and helps find them faster
    class Meta:
        ordering = ['name']
        indexes = [
            models.Index(fields=['id', 'slug']),
            models.Index(fields=['name']),
            models.Index(fields=['-created']),
        ]

    # Shows the product name
    def __str__(self):
        return self.name

    # Creates a link to each product
    def get_absolute_url(self):
        return reverse(
            'shop:product_detail',
            args=[self.id, self.slug]
        )