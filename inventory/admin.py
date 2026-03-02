from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Supplier, Material, StockMovement

@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'email')
    search_fields = ('name', 'phone', 'email')

@admin.register(Material)
class MaterialAdmin(admin.ModelAdmin):
    list_display = ('name', 'supplier', 'quantity', 'unit', 'reorder_level')
    search_fields = ('name', 'supplier__name')
    list_filter = ('supplier', 'unit')

@admin.register(StockMovement)
class StockMovementAdmin(admin.ModelAdmin):
    list_display = ('material', 'movement_type', 'quantity', 'date', 'recorded_by')
    list_filter = ('movement_type', 'date')
    search_fields = ('material__name', 'recorded_by__username')
