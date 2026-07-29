from django.contrib import admin
from .models import Product, Box, Order, OrderItem

# Register your models here.

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'length', 'width', 'height', 'weight')
    search_fields = ('name',)
    ordering = ('name',)

@admin.register(Box)
class BoxAdmin(admin.ModelAdmin):
    list_display = ('name', 'internal_length', 'internal_width', 'internal_height', 'max_weight', 'cost')
    search_fields = ('name',)
    list_filter = ('cost',)
    ordering = ('cost',)  # Sorting by cost is helpful since our algorithm cares about the cheapest box

# Using an Inline allows us to add products to an order on the same page
class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 1  # Provides one blank row by default

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'created_at')
    list_filter = ('created_at',)
    inlines = [OrderItemInline]