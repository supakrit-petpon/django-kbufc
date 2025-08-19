from django.contrib import admin

# Register your models here.
from django.contrib import admin

from app_matchs.forms import MatchForm
from app_teams.models import Player
from .models import Match, MatchLineup, MatchEvent

class MatchLineupInline(admin.TabularInline):
    model = MatchLineup
    extra = 11   # เผื่อใส่ 11 ตัวจริง
    min_num = 11
    max_num = 18  # 11+7 สำรอง
    autocomplete_fields = ['player']

class MatchEventInline(admin.TabularInline):
    model = MatchEvent
    extra = 1
    autocomplete_fields = ['player', 'related_player']
    ordering = ['minutes']

@admin.register(Match)
class MatchAdmin(admin.ModelAdmin):
    form = MatchForm
    list_display = ('home_team', 'away_team', 'match_datetime', 'stadium', 'match_status')
    list_filter = ('match_status', 'competition_season')
    search_fields = ('home_team__team__name', 'away_team__team__name', 'stadium')

    inlines = [MatchLineupInline, MatchEventInline]

@admin.register(Player)
class PlayerAdmin(admin.ModelAdmin):
    search_fields = ['name']  # field ที่จะใช้ autocomplete search