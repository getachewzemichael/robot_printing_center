from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import ProductionOrderForm, ProductionMaterialForm
from .models import ProductionOrder, ProductionMaterial

@login_required
def order_list(request):
    orders = ProductionOrder.objects.all()
    return render(request, 'production/order_list.html', {'orders': orders})

@login_required
def add_order(request):
    form = ProductionOrderForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('production:order_list')
    return render(request, 'production/add_order.html', {'form': form})

@login_required
def add_production_material(request):
    form = ProductionMaterialForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('production:order_list')
    return render(request, 'production/add_material.html', {'form': form})
