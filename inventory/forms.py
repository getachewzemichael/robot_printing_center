from django import forms
from .models import Supplier, Material, StockMovement

class SupplierForm(forms.ModelForm):
    class Meta:
        model = Supplier
        fields = ['name', 'email', 'phone']
        widgets = {
            'name': forms.TextInput(attrs={'class':'form-control'}),
            'email': forms.EmailInput(attrs={'class':'form-control'}),
            'phone': forms.TextInput(attrs={'class':'form-control'}),
        }

class MaterialForm(forms.ModelForm):
    class Meta:
        model = Material
        fields = ['name', 'supplier', 'quantity', 'unit']
        widgets = {
            'name': forms.TextInput(attrs={'class':'form-control'}),
            'supplier': forms.Select(attrs={'class':'form-select'}),
            'quantity': forms.NumberInput(attrs={'class':'form-control'}),
            'unit': forms.TextInput(attrs={'class':'form-control'}),
        }

class StockMovementForm(forms.ModelForm):
    class Meta:
        model = StockMovement
        fields = ['material', 'quantity', 'movement_type']
        widgets = {
            'material': forms.Select(attrs={'class':'form-select'}),
            'quantity': forms.NumberInput(attrs={'class':'form-control'}),
            'movement_type': forms.Select(attrs={'class':'form-select'}),
        }
