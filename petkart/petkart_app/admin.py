from django.contrib import admin
from .models import Product

# Register your models here.

class ProductAdmin(admin.ModelAdmin):
    list_display=['id','name','price','pdetails','cat','is_active']
    list_filter=['cat','is_active']

admin.site.register(Product,ProductAdmin)

class ProductAdmin(admin.ModelAdmin):
    list_display=['Title','Content']
   # list_filter=['cat','is_active']

#admin.site.register(Product,ProductAdmin)



# from django.contrib import admin
# from .models import Post

# class PostAdmin(admin.ModelAdmin):
#     list_display = ['title', 'short_content', 'author_username', 'updated_at', 'created_at']
#     list_filter = ['author']
#     search_fields = ['title', 'content', 'author__username']

#     def short_content(self, obj):
#         return obj.content[:100] + '...' if len(obj.content) > 100 else obj.content
#     short_content.short_description = 'Content'

#     def author_username(self, obj):
#         return obj.author.username
#     author_username.short_description = 'Author Username'

# admin.site.register(Post, PostAdmin)
