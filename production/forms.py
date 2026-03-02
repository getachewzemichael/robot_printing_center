from django import forms
from .models import ProductionOrder, ProductionMaterial

class ProductionOrderForm(forms.ModelForm):
    class Meta:
        model = ProductionOrder
        fields = ['order_number', 'product_name', 'quantity', 'status']
        widgets = {
            'order_number': forms.TextInput(attrs={'class':'form-control'}),
            'product_name': forms.TextInput(attrs={'class':'form-control'}),
            'quantity': forms.NumberInput(attrs={'class':'form-control'}),
            'status': forms.Select(attrs={'class':'form-select'}),
        }

class ProductionMaterialForm(forms.ModelForm):
    class Meta:
        model = ProductionMaterial
        fields = ['order', 'material', 'quantity']
        widgets = {
            'order': forms.Select(attrs={'class':'form-select'}),
            'material': forms.Select(attrs={'class':'form-select'}),
            'quantity': forms.NumberInput(attrs={'class':'form-control'}),
        }
