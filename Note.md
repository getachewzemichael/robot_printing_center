robot_printing_center/        <-- Django Project Root
│
├── env/                     <-- Virtual environment
│
├── manage.py
├── requirements.txt         <-- All dependencies
├── README.md
│
├── robot_printing_center/   <-- Main project settings
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── accounts/                <-- User accounts & roles
│   ├── migrations/
│   ├── templates/accounts/
│   │   ├── login.html
│   │   └── profile.html
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   └── serializers.py       <-- For APIs (optional)
│
├── inventory/               <-- Materials, Suppliers, Stock Movement
│   ├── migrations/
│   ├── templates/inventory/
│   │   ├── add_supplier.html
│   │   ├── add_material.html
│   │   └── stock_movement.html
│   ├── admin.py
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   └── urls.py
│
├── production/              <-- Garment production
│   ├── migrations/
│   ├── templates/production/
│   │   └── production_order.html
│   ├── admin.py
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   └── urls.py
│
├── shop/                    <-- Products for store
│   ├── migrations/
│   ├── templates/shop/
│   │   └── product_list.html
│   ├── admin.py
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   └── urls.py
│
├── sales/                   <-- Customers & sales
│   ├── migrations/
│   ├── templates/sales/
│   │   ├── add_customer.html
│   │   └── create_sale.html
│   ├── admin.py
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   └── urls.py
│
├── dashboard/               <-- Dashboard & charts
│   ├── templates/dashboard/
│   │   └── dashboard.html
│   ├── views.py
│   └── urls.py
│
├── static/                  <-- CSS, JS, images
│   ├── css/
│   ├── js/
│   └── images/
│
├── media/                   <-- Uploaded files (e.g., product images)
│
└── templates/               <-- Base templates
    ├── base.html
    └── navbar.html
