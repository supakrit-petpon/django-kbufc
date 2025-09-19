from app_competitions.models import Season
from datetime import datetime

from app_general.models import Sponsor
from app_teams.models import TeamType

def latest_season_context(request):
    try:
        latest_season = Season.objects.latest('start_year')
        latest_year = latest_season.start_year
    except Season.DoesNotExist:
        current_date_time = datetime.now()
        latest_year = current_date_time.year

    return {
        'LATEST_YEAR': latest_year
    }

def team_type_context(request):
    try:
        team_type = TeamType.objects.all()
    except TeamType.DoesNotExist:
        team_type = None
        
    return {
        'TEAM_TYPES': team_type
    }

def sponsor_context(request):
    sponsor = Sponsor.objects.filter(is_support=True)

    return {'SPONSORS': sponsor}
