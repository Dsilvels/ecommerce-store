from django import forms

# Lets customers choose between 1 and 9 items
PRODUCT_QUANTITY_CHOICES = [(i, str(i)) for i in range(1, 10)]


# Creates the form for adding products to the cart
class CartAddProductForm(forms.Form):

    # Lets the customer choose how many items they want
    quantity = forms.TypedChoiceField(
        choices=PRODUCT_QUANTITY_CHOICES,
        coerce=int
    )

    # Controls whether to replace or add to the quantity
    override = forms.BooleanField(
        required=False,
        initial=False,
        widget=forms.HiddenInput
    )