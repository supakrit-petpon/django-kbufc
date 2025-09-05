from django.contrib import admin

from app_teams.forms import PlayerForm, StaffForm, TeamForm, TeamTypeForm
from app_teams.models import Player, Staff, Team, TeamType

# Register your models here.
@admin.register(TeamType)
class TeamTypeAdmin(admin.ModelAdmin):
    list_display = ('get_name',)
    exclude = ('slug',)
    form = TeamTypeForm
    
    def get_name(self, obj):
        return f"{obj.name}"
    get_name.short_description = 'ประเภททีม'

@admin.register(Team)
class TeamAdmin(admin.ModelAdmin):
    list_display = ('name', 'acronym', 'team_type')
    list_filter = ['team_type']
    ordering = ['team_type']
    form = TeamForm

@admin.register(Player)
class PlayerAdmin(admin.ModelAdmin):
    list_display = ('get_fullname', 'get_shirt_number', 'get_position', 'get_gender' ,'get_is_stay')
    search_fields = ['name', 'shirt_number']
    list_filter = ('is_stay', 'position', 'gender')
    ordering = ['is_stay', 'shirt_number']
    form = PlayerForm
    exclude = ('slug',)

    def get_fullname(self, obj):
        return f"{obj.first_name} {obj.last_name}"
    get_fullname.short_description = 'ชื่อ-นามสกุล'

    def get_shirt_number(self, obj):
        return f"{obj.shirt_number}"
    get_shirt_number.short_description = 'เบอร์เสื้อ'

    def get_position(self, obj):
        return f"{obj.position}"
    get_position.short_description = 'เพศ'

    def get_gender(self, obj):
        return f"{obj.gender}"
    get_gender.short_description = 'เพศ'

    def get_is_stay(self, obj):
        return f"{obj.is_stay}"
    get_is_stay.short_description = 'ยังอยู่กับทีม'

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == "team":
            kwargs["queryset"] = Team.objects.filter(name__istartswith='Kasem')
        return super().formfield_for_foreignkey(db_field, request, **kwargs)

@admin.register(Staff)
class StaffAdmin(admin.ModelAdmin):
    list_display = ('get_fullname',)
    search_fields = ['name']  # field ที่จะใช้ autocomplete search
    form = StaffForm

    def get_fullname(self, obj):
        return f"{obj.first_name} {obj.last_name}"
    get_fullname.short_description = 'ชื่อ-นามสกุล'

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == "team":
            kwargs["queryset"] = Team.objects.filter(name__istartswith='Kasem')
        return super().formfield_for_foreignkey(db_field, request, **kwargs)
