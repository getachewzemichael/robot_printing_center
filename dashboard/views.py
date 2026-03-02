from django.shortcuts import render
from inventory.models import Material
from production.models import ProductionOrder
from shop.models import Product
from sales.models import Sale
from django.db.models import Sum

def dashboard(request):
    # Inventory KPIs
    total_materials = Material.objects.count()
    low_stock = Material.objects.filter(quantity__lt=10)
    total_stock_quantity = Material.objects.aggregate(Sum('quantity'))['quantity__sum'] or 0

    # Production KPIs
    total_orders = ProductionOrder.objects.count()
    pending_orders = ProductionOrder.objects.filter(status='pending').count()
    completed_orders = ProductionOrder.objects.filter(status='completed').count()

    # Shop KPIs
    total_products = Product.objects.count()
    # Ensure this field matches your Product model
    total_product_stock = Product.objects.aggregate(Sum('quantity_in_stock'))['quantity_in_stock__sum'] or 0

    # Sales KPIs
    total_sales = Sale.objects.aggregate(Sum('total_amount'))['total_amount__sum'] or 0

    context = {
        'total_materials': total_materials,
        'low_stock': low_stock,
        'total_stock_quantity': total_stock_quantity,
        'total_orders': total_orders,
        'pending_orders': pending_orders,
        'completed_orders': completed_orders,
        'total_products': total_products,
        'total_product_stock': total_product_stock,
        'total_sales': total_sales,
    }

    # Use correct template path (no need for 'templates/' prefix)
    return render(request, 'templates/dashboard.html', context)
