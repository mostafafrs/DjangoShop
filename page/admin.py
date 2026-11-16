from django.contrib import admin
from .models import Product , ProductCategory , Order , OrderItem

class model_admin(admin.ModelAdmin):
    prepopulated_fields = {
        "slug" : ["title"]
    }
    list_display = ['title' , 'price', 'is_active' , 'is_delete']
    list_editable= ['price', 'is_active']
    list_filter = ['category' , 'is_active']
    
    
admin.site.register(Product ,model_admin)
admin.site.register(ProductCategory)
admin.site.register(Order)
admin.site.register(OrderItem)


