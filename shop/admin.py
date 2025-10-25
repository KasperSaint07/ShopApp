from django.contrib import admin
from .models import Product, Order, OrderItem


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ['product', 'quantity', 'total_display']

    def total_display(self, obj):
        return obj.total
    total_display.short_description = "Total"


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'created_at')
    search_fields = ('name',)
    ordering = ('name',)


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer_name', 'customer_email', 'created_at', 'total_price')
    search_fields = ('customer_name', 'customer_email')
    ordering = ('-created_at',)
    inlines = [OrderItemInline]


#видеть OrderItem отдельно
@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ('order', 'product', 'quantity', 'total_display')

    def total_display(self, obj):
        return obj.total
    total_display.short_description = "Total"
