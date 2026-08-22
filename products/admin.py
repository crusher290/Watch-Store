from django.contrib import admin
from .models import *

admin.site.register(Product)
class Product(admin.ModelAdmin):
    list_display = ('meta_title', 'slug')
admin.site.register(Brand)
admin.site.register(Category)
admin.site.register(ProductImage)
admin.site.register(ProductColor)
