from django.contrib import admin
from .models import (
    Distributor, Category, Product,
    ProductOrder, OrderItem,
    SalesInventory, UseInventory, InUseInventory,
    CustomerSale, SaleItem
)


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 1


class SaleItemInline(admin.TabularInline):
    model = SaleItem
    extra = 1


@admin.register(Distributor)
class DistributorAdmin(admin.ModelAdmin):
    list_display = ['name', 'contact_person', 'phone', 'email', 'is_active']
    list_filter  = ['is_active']
    search_fields = ['name', 'phone', 'email']


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name']


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display  = ['name', 'sku', 'category', 'current_stock', 'purchase_price', 'selling_price', 'is_for_sale', 'is_for_use']
    list_filter   = ['category', 'is_for_sale', 'is_for_use']
    search_fields = ['name', 'sku']


@admin.register(ProductOrder)
class ProductOrderAdmin(admin.ModelAdmin):
    list_display = ['order_number', 'distributor', 'order_date', 'status', 'total_amount']
    list_filter  = ['status', 'distributor']
    inlines      = [OrderItemInline]


@admin.register(SalesInventory)
class SalesInventoryAdmin(admin.ModelAdmin):
    list_display = ['product', 'quantity', 'batch_number', 'expiry_date', 'added_on']


@admin.register(UseInventory)
class UseInventoryAdmin(admin.ModelAdmin):
    list_display = ['product', 'quantity', 'batch_number', 'expiry_date', 'added_on']


@admin.register(InUseInventory)
class InUseInventoryAdmin(admin.ModelAdmin):
    list_display = ['product', 'quantity_taken', 'taken_by', 'service_name', 'taken_on', 'is_active']


@admin.register(CustomerSale)
class CustomerSaleAdmin(admin.ModelAdmin):
    list_display = ['invoice_number', 'customer_name', 'sale_date', 'total_amount', 'payment_method']
    inlines      = [SaleItemInline]
