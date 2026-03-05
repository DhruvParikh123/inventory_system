from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.utils import timezone
from django.db.models import Sum, Count, Q
from .models import (
    Distributor, Category, Product,
    ProductOrder, OrderItem,
    SalesInventory, UseInventory, InUseInventory,
    CustomerSale, SaleItem
)
from .forms import (
    DistributorForm, CategoryForm, ProductForm,
    ProductOrderForm, OrderItemFormSet,
    SalesInventoryForm, UseInventoryForm,
    InUseInventoryForm, ReturnInUseForm,
    CustomerSaleForm, SaleItemFormSet
)


# ─── Auth ─────────────────────────────────────────────────────────────────────
def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        user = authenticate(request, username=request.POST['username'], password=request.POST['password'])
        if user:
            login(request, user)
            return redirect('dashboard')
        messages.error(request, 'Invalid credentials.')
    return render(request, 'inventory/login.html')


def logout_view(request):
    logout(request)
    return redirect('login')


# ─── Dashboard ────────────────────────────────────────────────────────────────
@login_required
def dashboard(request):
    ctx = {
        'total_products':    Product.objects.count(),
        'low_stock_products': Product.objects.filter(current_stock__lte=5).count(),
        'pending_orders':    ProductOrder.objects.filter(status='pending').count(),
        'active_distributors': Distributor.objects.filter(is_active=True).count(),
        'total_sales_today': CustomerSale.objects.filter(sale_date__date=timezone.now().date()).count(),
        'in_use_count':      InUseInventory.objects.filter(is_active=True).count(),
        'recent_orders':     ProductOrder.objects.select_related('distributor').order_by('-order_date')[:5],
        'low_stock_items':   Product.objects.filter(current_stock__lte=5).order_by('current_stock')[:5],
        'recent_sales':      CustomerSale.objects.order_by('-sale_date')[:5],
    }
    return render(request, 'inventory/dashboard.html', ctx)


# ─── 1. Product Menu ───────────────────────────────────────────────────────────
@login_required
def product_list(request):
    q       = request.GET.get('q', '')
    cat_id  = request.GET.get('category', '')
    products = Product.objects.select_related('category', 'distributor')
    if q:
        products = products.filter(Q(name__icontains=q) | Q(sku__icontains=q))
    if cat_id:
        products = products.filter(category_id=cat_id)
    return render(request, 'inventory/product_list.html', {
        'products': products,
        'categories': Category.objects.all(),
        'q': q, 'cat_id': cat_id,
    })


@login_required
def product_create(request):
    form = ProductForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Product added successfully.')
        return redirect('product_list')
    return render(request, 'inventory/product_form.html', {'form': form, 'title': 'Add Product'})


@login_required
def product_edit(request, pk):
    product = get_object_or_404(Product, pk=pk)
    form = ProductForm(request.POST or None, request.FILES or None, instance=product)
    if form.is_valid():
        form.save()
        messages.success(request, 'Product updated.')
        return redirect('product_list')
    return render(request, 'inventory/product_form.html', {'form': form, 'title': 'Edit Product'})


@login_required
def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        product.delete()
        messages.success(request, 'Product deleted.')
        return redirect('product_list')
    return render(request, 'inventory/confirm_delete.html', {'object': product, 'type': 'Product'})


@login_required
def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'inventory/product_detail.html', {'product': product})


# ─── 2. Sales Inventory ────────────────────────────────────────────────────────
@login_required
def sales_inventory_list(request):
    items = SalesInventory.objects.select_related('product', 'order').order_by('-added_on')
    return render(request, 'inventory/sales_inventory_list.html', {'items': items})


@login_required
def sales_inventory_create(request):
    form = SalesInventoryForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Sales inventory entry added.')
        return redirect('sales_inventory_list')
    return render(request, 'inventory/generic_form.html', {'form': form, 'title': 'Add Sales Inventory'})


@login_required
def sales_inventory_edit(request, pk):
    item = get_object_or_404(SalesInventory, pk=pk)
    form = SalesInventoryForm(request.POST or None, instance=item)
    if form.is_valid():
        form.save()
        messages.success(request, 'Updated.')
        return redirect('sales_inventory_list')
    return render(request, 'inventory/generic_form.html', {'form': form, 'title': 'Edit Sales Inventory'})


@login_required
def sales_inventory_delete(request, pk):
    item = get_object_or_404(SalesInventory, pk=pk)
    if request.method == 'POST':
        item.delete()
        messages.success(request, 'Deleted.')
        return redirect('sales_inventory_list')
    return render(request, 'inventory/confirm_delete.html', {'object': item, 'type': 'Sales Inventory'})


# ─── 3. Use Inventory ─────────────────────────────────────────────────────────
@login_required
def use_inventory_list(request):
    items = UseInventory.objects.select_related('product', 'order').order_by('-added_on')
    return render(request, 'inventory/use_inventory_list.html', {'items': items})


@login_required
def use_inventory_create(request):
    form = UseInventoryForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Use inventory entry added.')
        return redirect('use_inventory_list')
    return render(request, 'inventory/generic_form.html', {'form': form, 'title': 'Add Use Inventory'})


@login_required
def use_inventory_edit(request, pk):
    item = get_object_or_404(UseInventory, pk=pk)
    form = UseInventoryForm(request.POST or None, instance=item)
    if form.is_valid():
        form.save()
        messages.success(request, 'Updated.')
        return redirect('use_inventory_list')
    return render(request, 'inventory/generic_form.html', {'form': form, 'title': 'Edit Use Inventory'})


@login_required
def use_inventory_delete(request, pk):
    item = get_object_or_404(UseInventory, pk=pk)
    if request.method == 'POST':
        item.delete()
        messages.success(request, 'Deleted.')
        return redirect('use_inventory_list')
    return render(request, 'inventory/confirm_delete.html', {'object': item, 'type': 'Use Inventory'})


# ─── 4. In-Use Inventory ──────────────────────────────────────────────────────
@login_required
def in_use_inventory_list(request):
    active   = InUseInventory.objects.filter(is_active=True).select_related('product', 'taken_by')
    returned = InUseInventory.objects.filter(is_active=False).select_related('product', 'taken_by')
    return render(request, 'inventory/in_use_inventory_list.html', {
        'active_items': active, 'returned_items': returned
    })


@login_required
def in_use_inventory_create(request):
    form = InUseInventoryForm(request.POST or None)
    if form.is_valid():
        obj = form.save(commit=False)
        obj.taken_by = request.user
        obj.save()
        messages.success(request, 'In-use entry created.')
        return redirect('in_use_inventory_list')
    return render(request, 'inventory/generic_form.html', {'form': form, 'title': 'Mark Product In-Use'})


@login_required
def in_use_inventory_return(request, pk):
    item = get_object_or_404(InUseInventory, pk=pk)
    form = ReturnInUseForm(request.POST or None, instance=item)
    if form.is_valid():
        obj = form.save(commit=False)
        obj.is_active    = False
        obj.returned_on  = timezone.now()
        obj.save()
        messages.success(request, 'Product marked as returned.')
        return redirect('in_use_inventory_list')
    return render(request, 'inventory/generic_form.html', {'form': form, 'title': 'Return Product'})


@login_required
def in_use_inventory_delete(request, pk):
    item = get_object_or_404(InUseInventory, pk=pk)
    if request.method == 'POST':
        item.delete()
        messages.success(request, 'Deleted.')
        return redirect('in_use_inventory_list')
    return render(request, 'inventory/confirm_delete.html', {'object': item, 'type': 'In-Use Inventory'})


# ─── 5. Product Order ─────────────────────────────────────────────────────────
@login_required
def order_list(request):
    orders = ProductOrder.objects.select_related('distributor', 'ordered_by').order_by('-order_date')
    return render(request, 'inventory/order_list.html', {'orders': orders})


@login_required
def order_create(request):
    form    = ProductOrderForm(request.POST or None)
    formset = OrderItemFormSet(request.POST or None)
    if form.is_valid() and formset.is_valid():
        order = form.save(commit=False)
        order.ordered_by = request.user
        order.save()
        formset.instance = order
        formset.save()
        order.calculate_total()
        messages.success(request, f'Order #{order.order_number} created.')
        return redirect('order_list')
    return render(request, 'inventory/order_form.html', {
        'form': form, 'formset': formset, 'title': 'Create Order'
    })


@login_required
def order_detail(request, pk):
    order = get_object_or_404(ProductOrder, pk=pk)
    return render(request, 'inventory/order_detail.html', {'order': order})


@login_required
def order_edit(request, pk):
    order   = get_object_or_404(ProductOrder, pk=pk)
    form    = ProductOrderForm(request.POST or None, instance=order)
    formset = OrderItemFormSet(request.POST or None, instance=order)
    if form.is_valid() and formset.is_valid():
        form.save()
        formset.save()
        order.calculate_total()
        messages.success(request, 'Order updated.')
        return redirect('order_list')
    return render(request, 'inventory/order_form.html', {
        'form': form, 'formset': formset, 'title': 'Edit Order'
    })


@login_required
def order_delete(request, pk):
    order = get_object_or_404(ProductOrder, pk=pk)
    if request.method == 'POST':
        order.delete()
        messages.success(request, 'Order deleted.')
        return redirect('order_list')
    return render(request, 'inventory/confirm_delete.html', {'object': order, 'type': 'Order'})


# ─── 6. Distributor ───────────────────────────────────────────────────────────
@login_required
def distributor_list(request):
    distributors = Distributor.objects.annotate(order_count=Count('productorder'))
    return render(request, 'inventory/distributor_list.html', {'distributors': distributors})


@login_required
def distributor_create(request):
    form = DistributorForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Distributor added.')
        return redirect('distributor_list')
    return render(request, 'inventory/generic_form.html', {'form': form, 'title': 'Add Distributor'})


@login_required
def distributor_edit(request, pk):
    dist = get_object_or_404(Distributor, pk=pk)
    form = DistributorForm(request.POST or None, instance=dist)
    if form.is_valid():
        form.save()
        messages.success(request, 'Updated.')
        return redirect('distributor_list')
    return render(request, 'inventory/generic_form.html', {'form': form, 'title': 'Edit Distributor'})


@login_required
def distributor_delete(request, pk):
    dist = get_object_or_404(Distributor, pk=pk)
    if request.method == 'POST':
        dist.delete()
        messages.success(request, 'Distributor deleted.')
        return redirect('distributor_list')
    return render(request, 'inventory/confirm_delete.html', {'object': dist, 'type': 'Distributor'})


# ─── 7. Sell Products ─────────────────────────────────────────────────────────
@login_required
def sale_list(request):
    sales = CustomerSale.objects.select_related('sold_by').order_by('-sale_date')
    return render(request, 'inventory/sale_list.html', {'sales': sales})


@login_required
def sale_create(request):
    form    = CustomerSaleForm(request.POST or None)
    formset = SaleItemFormSet(request.POST or None)
    if form.is_valid() and formset.is_valid():
        sale = form.save(commit=False)
        sale.sold_by = request.user
        sale.save()
        formset.instance = sale
        items = formset.save(commit=False)
        for item in items:
            item.save()
            # Deduct stock
            item.product.current_stock = max(0, item.product.current_stock - item.quantity)
            item.product.save(update_fields=['current_stock'])
        for obj in formset.deleted_objects:
            obj.delete()
        sale.calculate_total()
        messages.success(request, f'Sale #{sale.invoice_number} recorded.')
        return redirect('sale_list')
    return render(request, 'inventory/sale_form.html', {
        'form': form, 'formset': formset, 'title': 'New Sale'
    })


@login_required
def sale_detail(request, pk):
    sale = get_object_or_404(CustomerSale, pk=pk)
    return render(request, 'inventory/sale_detail.html', {'sale': sale})


@login_required
def sale_delete(request, pk):
    sale = get_object_or_404(CustomerSale, pk=pk)
    if request.method == 'POST':
        sale.delete()
        messages.success(request, 'Sale deleted.')
        return redirect('sale_list')
    return render(request, 'inventory/confirm_delete.html', {'object': sale, 'type': 'Sale'})
