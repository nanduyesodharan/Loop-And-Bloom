from django.contrib import admin

from . import models

# Register your models here.

admin.site.register(models.Flower)

admin.site.register(models.Category)

admin.site.register(models.FlowerType)

admin.site.register(models.Color)

admin.site.register(models.WishList)

admin.site.register(models.Cart)

admin.site.register(models.DeliveryAddress)

@admin.register(models.Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('order_id', 'user', 'total_price', 'payment_option', 'status', 'created_at')
    list_filter = ('status', 'payment_option', 'created_at')
    search_fields = ('order_id', 'user__username')
    ordering = ('-created_at',)
