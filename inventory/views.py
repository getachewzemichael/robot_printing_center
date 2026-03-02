from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Supplier, Material, StockMovement
from .forms import SupplierForm, MaterialForm, StockMovementForm

# ------------------------------
# SUPPLIER
# ------------------------------
@login_required
def add_supplier(request):
    form = SupplierForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('inventory:add_supplier')
    suppliers = Supplier.objects.all()
    return render(request, 'inventory/add_supplier.html', {'form': form, 'suppliers': suppliers})

# ------------------------------
# MATERIAL
# ------------------------------
@login_required
def add_material(request):
    form = MaterialForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('inventory:add_material')
    materials = Material.objects.all()
    return render(request, 'inventory/add_material.html', {'form': form, 'materials': materials})

# ------------------------------
# STOCK MOVEMENT
# ------------------------------
@login_required
def stock_movement(request):
    form = StockMovementForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('inventory:stock_movement')
    movements = StockMovement.objects.all()
    return render(request, 'inventory/stock_movement.html', {'form': form, 'movements': movements})
