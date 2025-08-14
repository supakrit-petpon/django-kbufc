# admin.py
from django.contrib import admin
from .models import Competition, Season, CompetitionSeason

class CompetitionSeasonInline(admin.TabularInline):
    model = CompetitionSeason
    extra = 1  # จำนวน row เพิ่มใหม่

@admin.register(Competition)
class CompetitionAdmin(admin.ModelAdmin):
    list_display = ('name', 'get_seasons')
    inlines = [CompetitionSeasonInline]
    def get_seasons(self, obj):
        # ดึง Season ทั้งหมดที่เชื่อมกับ Competition
        return ", ".join([season.name for season in obj.seasons.all()])
    
    get_seasons.short_description = 'Seasons'  # ชื่อ column ใน admin

@admin.register(Season)
class SeasonAdmin(admin.ModelAdmin):
    list_display = ('name', 'start_year', 'end_year')
