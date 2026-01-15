from django.contrib import admin
from .models import Product, UserProfile, Order

class OrderAdmin(admin.ModelAdmin):
    list_display = ('order_id', 'amount', 'customer_name', 'date')

    def customer_name(self, obj):
        if obj.user:
            return obj.user.username
        return "Guest"
    
admin.site.register(Order, OrderAdmin)
admin.site.register(Product)
admin.site.register(UserProfile)