from django.contrib import admin
from .models import Category,Product,ProductImage,Order,OrderItem
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin): list_display=('name','slug'); prepopulated_fields={'slug':('name',)}
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin): list_display=('name','code','category','current_price','purity','available','featured'); list_filter=('category','purity','gold_color','available','featured'); search_fields=('name','code','description'); prepopulated_fields={'slug':('name',)}
admin.site.register(ProductImage)
class ItemInline(admin.TabularInline): model=OrderItem; extra=0; readonly_fields=('product','quantity','price')
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin): list_display=('number','full_name','phone','total','status','created_at'); list_filter=('status','created_at'); search_fields=('number','full_name','phone'); inlines=[ItemInline]
