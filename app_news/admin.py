from django.contrib import admin


from .models import News

# Register your models here.
class NewsAdmin(admin.ModelAdmin):
    list_display = ['title', 'created_at', 'team_type']
    search_fields = ['title', 'team_type']
    list_filter = ['created_at', 'team_type']

admin.site.register(News, NewsAdmin)