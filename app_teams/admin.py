from django.contrib import admin

from app_teams.models import Team

# Register your models here.
@admin.register(Team)
class TeamAdmin(admin.ModelAdmin):
    list_display = ('name', 'acronym', 'team_type')
    list_filter = ['name', 'team_type']