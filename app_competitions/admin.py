from django.contrib import admin

from app_competitions.forms import CompetitionSeasonInlineFormset, CompetitionSeasonTeamForm, CompetitionSeasonTeamInlineFormset, SeasonForm
from app_competitions.models import Competition, CompetitionSeason, CompetitionSeasonTeam, Season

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
    def get_model_perms(self, request):
        return {}

class CompetitionSeasonTeamInline(admin.TabularInline):
    model = CompetitionSeasonTeam
    form = CompetitionSeasonTeamForm
    formset = CompetitionSeasonTeamInlineFormset
    extra = 0
    verbose_name = "ทีม"
    verbose_name_plural = "ทีมที่เข้าร่วมแข่งขันทั้งหมด"

    #ให้เลือก team ที่มีเพศเดียวกันกับ competition เท่านั้น
    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == "team":
            obj_id = request.resolver_match.kwargs.get("object_id")
            if obj_id:
                from .models import CompetitionSeason, Team
                comp = CompetitionSeason.objects.filter(id=obj_id).first()
                if comp:
                    kwargs["queryset"] = Team.objects.filter(team_type=comp.competition.gender)
                    pass
        return super().formfield_for_foreignkey(db_field, request, **kwargs)

@admin.register(CompetitionSeason)
class CompetitionSeasonAdmin(admin.ModelAdmin):
    inlines = [CompetitionSeasonTeamInline]
    list_display = ('get_conpetition', 'get_seasons',)
    list_filter = ('season', 'season__name')

    def get_conpetition(self, obj):
        return obj.competition.name
    get_conpetition.short_description = 'รายการแข่งขัน'

    def get_seasons(self, obj):
        return obj.season.name
    get_seasons.short_description = 'ฤดูกาล'

