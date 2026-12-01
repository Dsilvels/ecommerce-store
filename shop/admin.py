from django.contrib import admin
from .models import Category, Product


# Allows me to manage categories on the admin page
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):

    # Shows the category name and slug
    list_display = ['name', 'slug']

    # Automatically fills in the slug
    prepopulated_fields = {'slug': ('name',)}


# Allows me to manage clothing products
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):

    # Shows product information on the admin page
    list_display = ['name', 'category', 'price', 'available', 'created', 'updated']

    # Lets me filter through products
    list_filter = ['available', 'created', 'updated']

    # Lets me change prices and availability
    list_editable = ['price', 'available']

    # Creates the slug from the product name
    prepopulated_fields = {'slug': ('name',)}