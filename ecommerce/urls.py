from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

# Connects all the pages on my website
urlpatterns = [
    # Admin page
    path('admin/', admin.site.urls),

    # Shopping cart page
    path('cart/', include('cart.urls', namespace='cart')),

    # Checkout page
    path('orders/', include('orders.urls', namespace='orders')),

    # Main shopping page
    path('', include('shop.urls', namespace='shop')),
]

# Allows product pictures to show while testing my website
if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )