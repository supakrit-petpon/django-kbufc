from django.contrib import admin

from app_general.forms import SponsorForm
from app_general.models import Sponsor

# Register your models here.
class SponsorAdmin(admin.ModelAdmin):
    list_display = ['name', 'is_support']
    search_fields = ['name']
    list_filter = ['is_support']
    form = SponsorForm

admin.site.register(Sponsor, SponsorAdmin)