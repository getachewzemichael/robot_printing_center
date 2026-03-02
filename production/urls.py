from django.urls import path
from . import views

app_name = 'production'

urlpatterns = [
    path('', views.order_list, name='order_list'),
    path('add/', views.add_order, name='add_order'),
    path('add-material/', views.add_production_material, name='add_production_material'),
]
