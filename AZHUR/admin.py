from django.contrib import admin
# from .models import Category, Content
#
# admin.site.register(Content)
# admin.site.register(Category)


from django.contrib import admin
from .models import Category, Content, Size, Profile


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('title',)


@admin.register(Content)
class ContentAdmin(admin.ModelAdmin):
    list_display = ('title', 'description', 'gender')
    list_filter = ('category', 'gender')
    search_fields = ('title', 'description')

admin.site.register(Size)
admin.site.register(Profile)






