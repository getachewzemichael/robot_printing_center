from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import ProductionOrder, ProductionMaterial

class ProductionMaterialInline(admin.TabularInline):
    model = ProductionMaterial
    extra = 1

@admin.register(ProductionOrder)
class ProductionOrderAdmin(admin.ModelAdmin):
    list_display = ('order_number', 'product_name', 'quantity', 'status', 'start_date', 'end_date', 'created_by')
    list_filter = ('status', 'start_date', 'end_date')
    search_fields = ('order_number', 'product_name')
    inlines = [ProductionMaterialInline]
