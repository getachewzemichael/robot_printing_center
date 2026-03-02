from django.contrib import admin
from .models import Product

class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'description', 'price', 'quantity_in_stock')  # match field name
    list_filter = ('quantity_in_stock',)  # match field name

admin.site.register(Product, ProductAdmin)
