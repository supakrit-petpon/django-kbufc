from django.contrib import admin
from app_competitions.models import CompetitionSeason
from app_matchs.forms import MatchDisciplineForm, MatchDisciplineFormset, MatchForm, MatchLineUpForm, MatchLineupInlineFormset, MatchScoreForm, MatchScoreFormset, MatchSubsitutionForm, MatchSubsitutionFormset
from app_teams.models import Player
from .models import Match, MatchDiscipline, MatchLineup, MatchScore, MatchSubstitution

class BaseMatchInline(admin.TabularInline):
    extra = 0

    def has_add_permission(self, request, obj=None):
        # ไม่ให้เพิ่ม inline ตอนยังไม่มี match
        if obj is None:  
            return False
        return super().has_add_permission(request, obj=obj)

    def has_change_permission(self, request, obj=None):
        if obj is None:
            return False
        return super().has_change_permission(request, obj=obj)

    def has_delete_permission(self, request, obj=None):
        if obj is None:
            return False
        return super().has_delete_permission(request, obj=obj)

    def get_extra(self, request, obj=None, **kwargs):
        # ไม่ให้มี formset ตอน add
        if obj is None:
            return 0
        return self.extra

class MatchLineupInline(BaseMatchInline):
    model = MatchLineup
    extra = 18
    max_num = 18  # 11+7 สำรอง
    formset = MatchLineupInlineFormset
    form = MatchLineUpForm
    verbose_name = "รายชื่อนักเตะ"
    ordering = ['-is_starting' ,'player__shirt_number']

    #แสดง player เฉพาะที่ competition.teamtype == player.gender and player.is_stay == True
    def formfield_for_foreignkey(self, db_field, request, **kwargs):
            if db_field.name == "player":
                match_id = request.resolver_match.kwargs.get("object_id")
                if match_id:
                    match = Match.objects.filter(id=match_id).first()
                    if match:
                        match_gender = match.competition_season.competition.gender
                        kwargs["queryset"] = Player.objects.filter(gender=match_gender).filter(is_stay=True).order_by('shirt_number')
            return super().formfield_for_foreignkey(db_field, request, **kwargs)

class MatchDisciplineInline(BaseMatchInline):
    model = MatchDiscipline
    extra = 0
    ordering = ['minutes']
    verbose_name = "การคาดโทษนักเตะ"
    form = MatchDisciplineForm
    formset = MatchDisciplineFormset

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        match_id = request.resolver_match.kwargs.get("object_id")
        if match_id and db_field.name == 'player':
            # 1) ตัวจริง 11 คน
            starting_players = MatchLineup.objects.filter(match_id=match_id,is_starting=True).values_list("player_id", flat=True)
            # 2) คนที่ถูกเปลี่ยนเข้าแล้ว
            sub_in_players = MatchSubstitution.objects.filter(match_id=match_id).values_list("player_in", flat=True)
            avaliable_players = set(starting_players).union(set(sub_in_players))
            kwargs["queryset"] = Player.objects.filter(
                id__in=avaliable_players
            ).order_by("shirt_number") 
        return super().formfield_for_foreignkey(db_field, request, **kwargs)
    def get_formset(self, request, obj=None, **kwargs):
        Formset = super().get_formset(request, obj, **kwargs)

        class CustomFormset(Formset):
            def __init__(self, *args, **kwargs):
                super().__init__(*args, **kwargs)
                for form in self.forms:
                    if form.instance.pk:  # ถ้าเป็น record เก่า
                        form.fields['player'].disabled = True  # ทำให้แก้ไม่ได้
                        form.fields['discipline_type'].disabled = True  # ทำให้แก้ไม่ได้
                        form.fields['minutes'].disabled = True  # ทำให้แก้ไม่ได้
                        form.fields['extra_time'].disabled = True  # ทำให้แก้ไม่ได้
        return CustomFormset

class MatchScoreInline(BaseMatchInline):
    model = MatchScore
    extra = 0
    ordering = ['minutes']
    verbose_name = "การทำประตู"
    form = MatchScoreForm
    formset = MatchScoreFormset

    #ตัวเลือกนักเตะ เฉพาะที่อยู่ใน match_lineup และยังไม่ถูกเปลี่ยนตัวออก
    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        match_id = request.resolver_match.kwargs.get("object_id")
        if match_id and db_field.name in ['player_score', 'player_assist']:
            # 1) ตัวจริง 11 คน
            starting_players = MatchLineup.objects.filter(match_id=match_id,is_starting=True).values_list("player_id", flat=True)
            # 2) คนที่ถูกเปลี่ยนเข้าแล้ว
            sub_in_players = MatchSubstitution.objects.filter(match_id=match_id).values_list("player_in", flat=True)
            avaliable_players = set(starting_players).union(set(sub_in_players))
            kwargs["queryset"] = Player.objects.filter(
                id__in=avaliable_players
            ).order_by("shirt_number") 
        return super().formfield_for_foreignkey(db_field, request, **kwargs)
    
    def get_formset(self, request, obj=None, **kwargs):
        Formset = super().get_formset(request, obj, **kwargs)

        class CustomFormset(Formset):
            def __init__(self, *args, **kwargs):
                super().__init__(*args, **kwargs)
                for form in self.forms:
                    if form.instance.pk:  # ถ้าเป็น record เก่า
                        form.fields['player_score'].disabled = True  # ทำให้แก้ไม่ได้
                        form.fields['player_assist'].disabled = True  # ทำให้แก้ไม่ได้
                        form.fields['minutes'].disabled = True  # ทำให้แก้ไม่ได้
                        form.fields['extra_time'].disabled = True  # ทำให้แก้ไม่ได้
                        form.fields['opponent_player_name'].disabled = True  # ทำให้แก้ไม่ได้
        return CustomFormset

class MatchSubstitutionInline(BaseMatchInline):
    model = MatchSubstitution
    extra = 0
    ordering = ['minutes']
    verbose_name = "การเปลี่ยนตัวผู้เล่น"
    formset = MatchSubsitutionFormset
    form = MatchSubsitutionForm

    #ตัวเลือกนักเตะ เฉพาะที่อยู่ใน match_lineup และยังไม่ถูกเปลี่ยนตัวออก
    def formfield_for_foreignkey(self, db_field, request, **kwargs):
            match_id = request.resolver_match.kwargs.get("object_id")
            if match_id and db_field.name in ['player_in', 'player_out']:
                if match_id and db_field.name == 'player_in':
                    subsitution_list = MatchLineup.objects.filter(match_id=match_id, is_starting=False).values_list("player_id", flat=True)
                    kwargs["queryset"] = Player.objects.filter(id__in=subsitution_list).order_by("shirt_number")
                if match_id and db_field.name == 'player_out':
                    # 1) ตัวจริง 11 คน
                    starting_players = MatchLineup.objects.filter(match_id=match_id,is_starting=True).values_list("player_id", flat=True)

                    # 2) คนที่ถูกเปลี่ยนเข้าแล้ว
                    sub_in_players = MatchSubstitution.objects.filter(match_id=match_id).values_list("player_in", flat=True)
                    avaliable_players = set(starting_players).union(set(sub_in_players))
                    kwargs["queryset"] = Player.objects.filter(
                        id__in=avaliable_players
                    ).order_by("shirt_number") 
            return super().formfield_for_foreignkey(db_field, request, **kwargs)
    
    def get_formset(self, request, obj=None, **kwargs):
        Formset = super().get_formset(request, obj, **kwargs)

        class CustomFormset(Formset):
            def __init__(self, *args, **kwargs):
                super().__init__(*args, **kwargs)
                for form in self.forms:
                    if form.instance.pk:  # ถ้าเป็น record เก่า
                        form.fields['player_in'].disabled = True  # ทำให้แก้ไม่ได้
                        form.fields['player_out'].disabled = True  # ทำให้แก้ไม่ได้
                        form.fields['minutes'].disabled = True  # ทำให้แก้ไม่ได้
                        form.fields['extra_time'].disabled = True  # ทำให้แก้ไม่ได้
        return CustomFormset

@admin.register(Match)
class MatchAdmin(admin.ModelAdmin):
    form = MatchForm
    list_display = ('get_home_team', 'get_away_team', 'get_match_datetime', 'get_competition_season', 'match_status')
    list_filter = ('match_status', 'competition_season__season__name', 'competition_season__competition__name', 'competition_season__competition__gender')
    search_fields = ('home_team__team__name', 'away_team__team__name', 'competition_season')
    inlines = [MatchLineupInline, MatchDisciplineInline, MatchScoreInline, MatchSubstitutionInline]

    def get_home_team(self, obj):
        return obj.home_team
    get_home_team.short_description = 'ทีมเหย้า'

    def get_away_team(self, obj):
        return obj.away_team
    get_away_team.short_description = 'ทีมเยือน'

    def get_match_datetime(self, obj):
        return obj.match_datetime
    get_match_datetime.short_description = 'วันเวลาแข่งขัน'

    def get_competition_season(self, obj):
        return obj.competition_season
    get_competition_season.short_description = 'รายการแข่งขัน'

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == 'competition_season':
            kwargs["queryset"] = CompetitionSeason.objects.order_by("season", "competition__gender")


        return super().formfield_for_foreignkey(db_field, request, **kwargs)