from django import forms
from django.contrib import admin

from app_competitions.forms import CompetitionForm, CompetitionSeasonInlineFormset, CompetitionSeasonTeamForm, CompetitionSeasonTeamInlineFormset, SeasonForm
from app_competitions.models import Competition, CompetitionSeason, CompetitionSeasonTeam, Season
from app_teams.models import Team


class CompetitionSeasonInline(admin.TabularInline):
    model = CompetitionSeason
    formset = CompetitionSeasonInlineFormset
    extra = 0

@admin.register(Season)
class SeasonAdmin(admin.ModelAdmin):
    list_display = ('get_season', 'get_start_year', 'get_end_year')
    list_filter = ('name', )
    form = SeasonForm
    inlines = [CompetitionSeasonInline] 

    def get_season(self, obj):
        return obj.name
    get_season.short_description = 'ฤดูกาล'

    def get_start_year(self, obj):
        return obj.start_year
    get_start_year.short_description = 'ปีที่เริ่มฤดูกาล'

    def get_end_year(self, obj):
        return obj.end_year
    get_end_year.short_description = 'ปีที่สิ้นสุดฤดูกาล'

@admin.register(Competition)
class CompetitionAdmin(admin.ModelAdmin):
    list_display = ('name', 'team_type')
    list_filter = ('team_type', )
    form = CompetitionForm
    exclude = ('slug',)


class CompetitionSeasonTeamInline(admin.TabularInline):
    model = CompetitionSeasonTeam
    form = CompetitionSeasonTeamForm
    formset = CompetitionSeasonTeamInlineFormset
    extra = 0
    # verbose_name = "ทีม"
    # verbose_name_plural = "ทีมที่เข้าร่วมแข่งขันทั้งหมด"

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == "team":
            competition_season_id = request.resolver_match.kwargs.get("object_id")
            if competition_season_id:
                comp = CompetitionSeason.objects.filter(id=competition_season_id).first()
                if comp:
                    kwargs["queryset"] = Team.objects.filter(team_type=comp.competition.team_type)
            kwargs['queryset'] = Team.objects.order_by('team_type')
        return super().formfield_for_foreignkey(db_field, request, **kwargs)
    
@admin.register(CompetitionSeason)
class CompetitionSeasonAdmin(admin.ModelAdmin):
    inlines = [CompetitionSeasonTeamInline]
    list_display = ('get_competition', 'get_seasons', 'get_team_type')
    list_filter = ('season', 'season__name', 'competition__team_type')
    ordering = ['season', 'competition__team_type']

    def get_competition(self, obj):
        return obj.competition.name
    get_competition.short_description = 'รายการแข่งขัน'

    def get_seasons(self, obj):
        return obj.season.name
    get_seasons.short_description = 'ฤดูกาล'

    def get_team_type(self, obj):
        return obj.competition.team_type
    get_team_type.short_description = 'ประเภททีม'

