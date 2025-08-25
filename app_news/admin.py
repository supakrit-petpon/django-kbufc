from django.contrib import admin

from .models import News

# Register your models here.
class NewsAdmin(admin.ModelAdmin):
    list_display = ['title', 'created_at', 'news_team_type']
    search_fields = ['title', 'news_team_type']
    list_filter = ['created_at', 'news_team_type']

admin.site.register(News, NewsAdmin)