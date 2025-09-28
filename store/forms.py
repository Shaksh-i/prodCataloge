from django import forms
from .models import Product
from django.core.exceptions import ValidationError

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'price', 'stock', 'category']

    def clean_stock(self):
        stock = self.cleaned_data.get('stock')
        if stock is None:
            return stock
        if stock < 0:
            raise ValidationError("Stock cannot be negative.")
        return stock

    def clean(self):
        cleaned = super().clean()
        name = cleaned.get('name')
        category = cleaned.get('category')
        if name and category:
            qs = Product.objects.filter(name=name, category=category)
            if self.instance.pk:
                qs = qs.exclude(pk=self.instance.pk)
            if qs.exists():
                raise ValidationError("A product with this name already exists in this category.")
        return cleaned
