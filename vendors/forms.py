from django import forms
from .models import Vendor

class VendorRegistrationForm(forms.ModelForm):
    name = forms.CharField(max_length=200, label='Vendor Name')
    category = forms.ChoiceField(choices=Vendor.CATEGORY_CHOICES, label='Service Category')
    price = forms.DecimalField(max_digits=10, decimal_places=2, label='Price (₹)')
    rating = forms.DecimalField(max_digits=3, decimal_places=2, initial=4.0, label='Rating')
    
    class Meta:
        model = Vendor
        fields = ['name', 'category', 'price', 'rating']
