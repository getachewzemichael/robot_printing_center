from django.urls import path
from . import views

app_name = 'sales'

urlpatterns = [
    path('customers/', views.customer_list, name='customer_list'),
    path('customers/add/', views.customer_add, name='customer_add'),
    path('', views.sale_list, name='sale_list'),
    path('add/', views.sale_add, name='sale_add'),
    path('<int:sale_id>/items/add/', views.sale_item_add, name='sale_item_add'),
]
