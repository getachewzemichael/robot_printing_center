from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from .models import Customer, Sale, SaleItem
from .forms import CustomerForm, SaleForm, SaleItemForm

# Customers
def customer_list(request):
    customers = Customer.objects.all()
    return render(request, 'sales/customer_list.html', {'customers': customers})

def customer_add(request):
    form = CustomerForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('sales:customer_list')
    return render(request, 'sales/customer_form.html', {'form': form})

# Sales
def sale_list(request):
    sales = Sale.objects.all()
    return render(request, 'sales/sale_list.html', {'sales': sales})

def sale_add(request):
    form = SaleForm(request.POST or None)
    if form.is_valid():
        sale = form.save()
        return redirect('sales:sale_item_add', sale_id=sale.id)
    return render(request, 'sales/sale_form.html', {'form': form})

def sale_item_add(request, sale_id):
    sale = get_object_or_404(Sale, id=sale_id)
    form = SaleItemForm(request.POST or None)
    if form.is_valid():
        item = form.save(commit=False)
        item.sale = sale
        item.save()
        return redirect('sales:sale_item_add', sale_id=sale.id)
    items = sale.items.all()
    return render(request, 'sales/sale_item_form.html', {'form': form, 'sale': sale, 'items': items})
