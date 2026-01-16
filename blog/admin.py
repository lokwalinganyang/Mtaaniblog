from django.contrib import admin
from .models import Post, Category, Advert

admin.site.site_header = "MTAANI BLOG ADMIN"
admin.site.site_title = "Mtaani Blog Portal"
admin.site.index_title = "Welcome to the Mtaani Blog Management"

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'is_featured', 'created_at')
    list_editable = ('is_featured',)
    search_fields = ('title', 'content')
    list_filter = ('is_featured', 'category', 'created_at')
    prepopulated_fields = {'slug': ('title',)}

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Advert)
class AdvertAdmin(admin.ModelAdmin):
    list_display = ('title', 'location', 'is_active')
    list_editable = ('is_active',)