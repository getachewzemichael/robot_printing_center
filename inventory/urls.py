from django.urls import path
from . import views

app_name = 'inventory'

urlpatterns = [
    path('suppliers/', views.add_supplier, name='add_supplier'),
    path('materials/', views.add_material, name='add_material'),
    path('stock/', views.stock_movement, name='stock_movement'),
]
