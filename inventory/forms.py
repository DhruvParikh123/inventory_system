from django import forms
from django.forms import inlineformset_factory
from .models import (
    Distributor, Category, Product,
    ProductOrder, OrderItem,
    SalesInventory, UseInventory, InUseInventory,
    CustomerSale, SaleItem
)


class DistributorForm(forms.ModelForm):
    class Meta:
        model = Distributor
        fields = ['name', 'contact_person', 'phone', 'email', 'address', 'gst_number', 'is_active']
        widgets = {
            'name':           forms.TextInput(attrs={'class': 'form-control'}),
            'contact_person': forms.TextInput(attrs={'class': 'form-control'}),
            'phone':          forms.TextInput(attrs={'class': 'form-control'}),
            'email':          forms.EmailInput(attrs={'class': 'form-control'}),
            'address':        forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'gst_number':     forms.TextInput(attrs={'class': 'form-control'}),
            'is_active':      forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name']
        widgets = {'name': forms.TextInput(attrs={'class': 'form-control'})}


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = [
            'name', 'category', 'distributor', 'sku', 'description',
            'unit', 'purchase_price', 'selling_price', 'min_stock_alert',
            'current_stock', 'is_for_sale', 'is_for_use', 'image'
        ]
        widgets = {
            'name':            forms.TextInput(attrs={'class': 'form-control'}),
            'category':        forms.Select(attrs={'class': 'form-select'}),
            'distributor':     forms.Select(attrs={'class': 'form-select'}),
            'sku':             forms.TextInput(attrs={'class': 'form-control'}),
            'description':     forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'unit':            forms.Select(attrs={'class': 'form-select'}),
            'purchase_price':  forms.NumberInput(attrs={'class': 'form-control'}),
            'selling_price':   forms.NumberInput(attrs={'class': 'form-control'}),
            'min_stock_alert': forms.NumberInput(attrs={'class': 'form-control'}),
            'current_stock':   forms.NumberInput(attrs={'class': 'form-control'}),
            'is_for_sale':     forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'is_for_use':      forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class ProductOrderForm(forms.ModelForm):
    class Meta:
        model = ProductOrder
        fields = ['order_number', 'distributor', 'order_date', 'expected_date', 'status', 'notes']
        widgets = {
            'order_number':  forms.TextInput(attrs={'class': 'form-control'}),
            'distributor':   forms.Select(attrs={'class': 'form-select'}),
            'order_date':    forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'expected_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'status':        forms.Select(attrs={'class': 'form-select'}),
            'notes':         forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }


class OrderItemForm(forms.ModelForm):
    class Meta:
        model = OrderItem
        fields = ['product', 'quantity', 'unit_price', 'received_qty']
        widgets = {
            'product':      forms.Select(attrs={'class': 'form-select'}),
            'quantity':     forms.NumberInput(attrs={'class': 'form-control'}),
            'unit_price':   forms.NumberInput(attrs={'class': 'form-control'}),
            'received_qty': forms.NumberInput(attrs={'class': 'form-control'}),
        }


OrderItemFormSet = inlineformset_factory(
    ProductOrder, OrderItem, form=OrderItemForm,
    extra=1, can_delete=True
)


class SalesInventoryForm(forms.ModelForm):
    class Meta:
        model = SalesInventory
        fields = ['product', 'order', 'quantity', 'batch_number', 'expiry_date', 'notes']
        widgets = {
            'product':      forms.Select(attrs={'class': 'form-select'}),
            'order':        forms.Select(attrs={'class': 'form-select'}),
            'quantity':     forms.NumberInput(attrs={'class': 'form-control'}),
            'batch_number': forms.TextInput(attrs={'class': 'form-control'}),
            'expiry_date':  forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'notes':        forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }


class UseInventoryForm(forms.ModelForm):
    class Meta:
        model = UseInventory
        fields = ['product', 'order', 'quantity', 'batch_number', 'expiry_date', 'notes']
        widgets = {
            'product':      forms.Select(attrs={'class': 'form-select'}),
            'order':        forms.Select(attrs={'class': 'form-select'}),
            'quantity':     forms.NumberInput(attrs={'class': 'form-control'}),
            'batch_number': forms.TextInput(attrs={'class': 'form-control'}),
            'expiry_date':  forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'notes':        forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }


class InUseInventoryForm(forms.ModelForm):
    class Meta:
        model = InUseInventory
        fields = ['product', 'use_inventory', 'quantity_taken', 'service_name', 'taken_on', 'notes']
        widgets = {
            'product':        forms.Select(attrs={'class': 'form-select'}),
            'use_inventory':  forms.Select(attrs={'class': 'form-select'}),
            'quantity_taken': forms.NumberInput(attrs={'class': 'form-control'}),
            'service_name':   forms.TextInput(attrs={'class': 'form-control'}),
            'taken_on':       forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'notes':          forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }


class ReturnInUseForm(forms.ModelForm):
    class Meta:
        model = InUseInventory
        fields = ['quantity_returned', 'returned_on']
        widgets = {
            'quantity_returned': forms.NumberInput(attrs={'class': 'form-control'}),
            'returned_on':       forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
        }


class CustomerSaleForm(forms.ModelForm):
    class Meta:
        model = CustomerSale
        fields = ['invoice_number', 'customer_name', 'customer_phone', 'sale_date', 'payment_method', 'discount', 'notes']
        widgets = {
            'invoice_number':  forms.TextInput(attrs={'class': 'form-control'}),
            'customer_name':   forms.TextInput(attrs={'class': 'form-control'}),
            'customer_phone':  forms.TextInput(attrs={'class': 'form-control'}),
            'sale_date':       forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'payment_method':  forms.Select(attrs={'class': 'form-select'}),
            'discount':        forms.NumberInput(attrs={'class': 'form-control'}),
            'notes':           forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }


class SaleItemForm(forms.ModelForm):
    class Meta:
        model = SaleItem
        fields = ['product', 'quantity', 'unit_price']
        widgets = {
            'product':    forms.Select(attrs={'class': 'form-select'}),
            'quantity':   forms.NumberInput(attrs={'class': 'form-control'}),
            'unit_price': forms.NumberInput(attrs={'class': 'form-control'}),
        }


SaleItemFormSet = inlineformset_factory(
    CustomerSale, SaleItem, form=SaleItemForm,
    extra=1, can_delete=True
)
