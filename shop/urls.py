from django.urls import path
from . import views

# Name of my shop app
app_name = 'shop'

# Links to the different shopping pages
urlpatterns = [

    # Shows all clothing items
    path('', views.product_list, name='product_list'),

    # Shows clothing by category
    path('<slug:category_slug>/', views.product_list, name='product_list_by_category'),

    # Shows information about a specific product
    path('<int:id>/<slug:slug>/', views.product_detail, name='product_detail'),
]