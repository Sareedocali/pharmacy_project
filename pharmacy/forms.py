from django import forms
from django.core.validators import MinValueValidator
from .models import Medicine, Sale

class MedicineForm(forms.ModelForm):
    price = forms.DecimalField(label="Price (USD)", max_digits=8, decimal_places=2, validators=[MinValueValidator(0)])
    class Meta:
        model = Medicine
        fields = "__all__"
        widgets = {"expiry_date": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d")}

class SaleForm(forms.ModelForm):
    quantity = forms.IntegerField(min_value=1)
    class Meta:
        model = Sale
        fields = ["medicine", "quantity"]
