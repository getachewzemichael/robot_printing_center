from django.contrib import admin
from .models import Customer, Sale, SaleItem

class SaleItemInline(admin.TabularInline):
    model = SaleItem
    extra = 1

class SaleAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer', 'date', 'total_amount')  # removed 'created_by'
    inlines = [SaleItemInline]

class CustomerAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone')

admin.site.register(Sale, SaleAdmin)
admin.site.register(Customer, CustomerAdmin)
