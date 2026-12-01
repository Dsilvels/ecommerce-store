from django import forms
from .models import Order


# Creates the form customers fill out at checkout
class OrderCreateForm(forms.ModelForm):
    class Meta:
        model = Order

        # Information needed to place an order
        fields = [
            'first_name',
            'last_name',
            'email',
            'address',
            'postal_code',
            'city'
        ]