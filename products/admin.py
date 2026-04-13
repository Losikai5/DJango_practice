from django.contrib import admin

from products.models import Product

# Register your models here.
class ProductAdmin(admin.ModelAdmin):
     list_display = ('name', 'description', 'average_rating', 'created_at')
     list_filter = ('created_at',)
     search_fields = ('name', 'description')
admin.site.register(Product, ProductAdmin)