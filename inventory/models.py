from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


# ─── 1. Distributor ────────────────────────────────────────────────────────────
class Distributor(models.Model):
    name        = models.CharField(max_length=200)
    contact_person = models.CharField(max_length=200, blank=True)
    phone       = models.CharField(max_length=20)
    email       = models.EmailField(blank=True)
    address     = models.TextField(blank=True)
    gst_number  = models.CharField(max_length=20, blank=True)
    is_active   = models.BooleanField(default=True)
    created_at  = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['name']


# ─── 2. Product Menu ───────────────────────────────────────────────────────────
class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = "Categories"


class Product(models.Model):
    UNIT_CHOICES = [
        ('ml', 'Milliliter'),
        ('l',  'Liter'),
        ('g',  'Gram'),
        ('kg', 'Kilogram'),
        ('pcs','Pieces'),
        ('box','Box'),
    ]
    name             = models.CharField(max_length=200)
    category         = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    distributor      = models.ForeignKey(Distributor, on_delete=models.SET_NULL, null=True, blank=True)
    sku              = models.CharField(max_length=50, unique=True)
    description      = models.TextField(blank=True)
    unit             = models.CharField(max_length=10, choices=UNIT_CHOICES, default='pcs')
    purchase_price   = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    selling_price    = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    min_stock_alert  = models.PositiveIntegerField(default=5)
    current_stock    = models.PositiveIntegerField(default=0)
    is_for_sale      = models.BooleanField(default=True,  help_text="Can be sold to customers")
    is_for_use       = models.BooleanField(default=True,  help_text="Used in salon services")
    image            = models.ImageField(upload_to='products/', blank=True, null=True)
    created_at       = models.DateTimeField(auto_now_add=True)
    updated_at       = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} ({self.sku})"

    @property
    def is_low_stock(self):
        return self.current_stock <= self.min_stock_alert

    class Meta:
        ordering = ['name']


# ─── 3. Product Order ──────────────────────────────────────────────────────────
class ProductOrder(models.Model):
    STATUS_CHOICES = [
        ('pending',   'Pending'),
        ('confirmed', 'Confirmed'),
        ('shipped',   'Shipped'),
        ('received',  'Received'),
        ('cancelled', 'Cancelled'),
    ]
    order_number  = models.CharField(max_length=50, unique=True)
    distributor   = models.ForeignKey(Distributor, on_delete=models.PROTECT)
    ordered_by    = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    order_date    = models.DateTimeField(default=timezone.now)
    expected_date = models.DateField(null=True, blank=True)
    received_date = models.DateField(null=True, blank=True)
    status        = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    notes         = models.TextField(blank=True)
    total_amount  = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    created_at    = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order #{self.order_number} - {self.distributor.name}"

    def calculate_total(self):
        total = sum(item.subtotal for item in self.items.all())
        self.total_amount = total
        self.save(update_fields=['total_amount'])

    class Meta:
        ordering = ['-order_date']


class OrderItem(models.Model):
    order         = models.ForeignKey(ProductOrder, related_name='items', on_delete=models.CASCADE)
    product       = models.ForeignKey(Product, on_delete=models.PROTECT)
    quantity      = models.PositiveIntegerField()
    unit_price    = models.DecimalField(max_digits=10, decimal_places=2)
    received_qty  = models.PositiveIntegerField(default=0)

    @property
    def subtotal(self):
        return self.quantity * self.unit_price

    def __str__(self):
        return f"{self.product.name} x {self.quantity}"


# ─── 4. Sales Inventory (ordered products for sale) ───────────────────────────
class SalesInventory(models.Model):
    product      = models.ForeignKey(Product, on_delete=models.CASCADE)
    order        = models.ForeignKey(ProductOrder, on_delete=models.SET_NULL, null=True, blank=True)
    quantity     = models.PositiveIntegerField()
    batch_number = models.CharField(max_length=50, blank=True)
    expiry_date  = models.DateField(null=True, blank=True)
    added_on     = models.DateTimeField(auto_now_add=True)
    notes        = models.TextField(blank=True)

    def __str__(self):
        return f"{self.product.name} — Sales Stock: {self.quantity}"

    class Meta:
        verbose_name = "Sales Inventory"
        verbose_name_plural = "Sales Inventory"
        ordering = ['-added_on']


# ─── 5. Use Inventory (ordered products for salon use) ────────────────────────
class UseInventory(models.Model):
    product      = models.ForeignKey(Product, on_delete=models.CASCADE)
    order        = models.ForeignKey(ProductOrder, on_delete=models.SET_NULL, null=True, blank=True)
    quantity     = models.PositiveIntegerField()
    batch_number = models.CharField(max_length=50, blank=True)
    expiry_date  = models.DateField(null=True, blank=True)
    added_on     = models.DateTimeField(auto_now_add=True)
    notes        = models.TextField(blank=True)

    def __str__(self):
        return f"{self.product.name} — Use Stock: {self.quantity}"

    class Meta:
        verbose_name = "Use Inventory"
        verbose_name_plural = "Use Inventory"
        ordering = ['-added_on']


# ─── 6. In-Use Inventory (currently being used in salon) ─────────────────────
class InUseInventory(models.Model):
    product          = models.ForeignKey(Product, on_delete=models.CASCADE)
    use_inventory    = models.ForeignKey(UseInventory, on_delete=models.SET_NULL, null=True, blank=True)
    quantity_taken   = models.PositiveIntegerField()
    taken_by         = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    service_name     = models.CharField(max_length=200, blank=True, help_text="Service it is being used for")
    taken_on         = models.DateTimeField(default=timezone.now)
    returned_on      = models.DateTimeField(null=True, blank=True)
    quantity_returned= models.PositiveIntegerField(default=0)
    is_active        = models.BooleanField(default=True)
    notes            = models.TextField(blank=True)

    def __str__(self):
        return f"{self.product.name} — In Use: {self.quantity_taken}"

    @property
    def quantity_consumed(self):
        return self.quantity_taken - self.quantity_returned

    class Meta:
        verbose_name = "In-Use Inventory"
        verbose_name_plural = "In-Use Inventory"
        ordering = ['-taken_on']


# ─── 7. Sell Products (sold to customers) ─────────────────────────────────────
class CustomerSale(models.Model):
    PAYMENT_CHOICES = [
        ('cash',   'Cash'),
        ('card',   'Card'),
        ('upi',    'UPI'),
        ('credit', 'Credit'),
    ]
    invoice_number = models.CharField(max_length=50, unique=True)
    customer_name  = models.CharField(max_length=200)
    customer_phone = models.CharField(max_length=20, blank=True)
    sale_date      = models.DateTimeField(default=timezone.now)
    sold_by        = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    payment_method = models.CharField(max_length=20, choices=PAYMENT_CHOICES, default='cash')
    discount       = models.DecimalField(max_digits=6, decimal_places=2, default=0)
    total_amount   = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    notes          = models.TextField(blank=True)
    created_at     = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Invoice #{self.invoice_number} — {self.customer_name}"

    def calculate_total(self):
        subtotal = sum(item.subtotal for item in self.sale_items.all())
        self.total_amount = subtotal - self.discount
        self.save(update_fields=['total_amount'])

    class Meta:
        ordering = ['-sale_date']


class SaleItem(models.Model):
    sale          = models.ForeignKey(CustomerSale, related_name='sale_items', on_delete=models.CASCADE)
    product       = models.ForeignKey(Product, on_delete=models.PROTECT)
    quantity      = models.PositiveIntegerField()
    unit_price    = models.DecimalField(max_digits=10, decimal_places=2)

    @property
    def subtotal(self):
        return self.quantity * self.unit_price

    def __str__(self):
        return f"{self.product.name} x {self.quantity}"
