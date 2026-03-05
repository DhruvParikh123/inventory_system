from django.urls import path
from . import views

urlpatterns = [
    # Auth
    path('login/',  views.login_view,  name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Dashboard
    path('', views.dashboard, name='dashboard'),

    # 1. Product Menu
    path('products/',               views.product_list,   name='product_list'),
    path('products/add/',           views.product_create, name='product_create'),
    path('products/<int:pk>/',      views.product_detail, name='product_detail'),
    path('products/<int:pk>/edit/', views.product_edit,   name='product_edit'),
    path('products/<int:pk>/delete/', views.product_delete, name='product_delete'),

    # 2. Sales Inventory
    path('sales-inventory/',                   views.sales_inventory_list,   name='sales_inventory_list'),
    path('sales-inventory/add/',               views.sales_inventory_create, name='sales_inventory_create'),
    path('sales-inventory/<int:pk>/edit/',     views.sales_inventory_edit,   name='sales_inventory_edit'),
    path('sales-inventory/<int:pk>/delete/',   views.sales_inventory_delete, name='sales_inventory_delete'),

    # 3. Use Inventory
    path('use-inventory/',                 views.use_inventory_list,   name='use_inventory_list'),
    path('use-inventory/add/',             views.use_inventory_create, name='use_inventory_create'),
    path('use-inventory/<int:pk>/edit/',   views.use_inventory_edit,   name='use_inventory_edit'),
    path('use-inventory/<int:pk>/delete/', views.use_inventory_delete, name='use_inventory_delete'),

    # 4. In-Use Inventory
    path('in-use/',                      views.in_use_inventory_list,   name='in_use_inventory_list'),
    path('in-use/add/',                  views.in_use_inventory_create, name='in_use_inventory_create'),
    path('in-use/<int:pk>/return/',      views.in_use_inventory_return, name='in_use_inventory_return'),
    path('in-use/<int:pk>/delete/',      views.in_use_inventory_delete, name='in_use_inventory_delete'),

    # 5. Product Orders
    path('orders/',                views.order_list,   name='order_list'),
    path('orders/create/',         views.order_create, name='order_create'),
    path('orders/<int:pk>/',       views.order_detail, name='order_detail'),
    path('orders/<int:pk>/edit/',  views.order_edit,   name='order_edit'),
    path('orders/<int:pk>/delete/', views.order_delete, name='order_delete'),

    # 6. Distributors
    path('distributors/',                views.distributor_list,   name='distributor_list'),
    path('distributors/add/',            views.distributor_create, name='distributor_create'),
    path('distributors/<int:pk>/edit/',  views.distributor_edit,   name='distributor_edit'),
    path('distributors/<int:pk>/delete/', views.distributor_delete, name='distributor_delete'),

    # 7. Sell Products
    path('sales/',                views.sale_list,   name='sale_list'),
    path('sales/new/',            views.sale_create, name='sale_create'),
    path('sales/<int:pk>/',       views.sale_detail, name='sale_detail'),
    path('sales/<int:pk>/delete/', views.sale_delete, name='sale_delete'),
]
