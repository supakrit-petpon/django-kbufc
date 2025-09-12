from django.urls import path

from app_teams.views import PlayersDetailsViews, PlayersViews, StaffsViews


urlpatterns = [
    path('players/<str:team_type>', PlayersViews.as_view(), name='players'),
    path('players/<str:team_type>/<slug:slug>', PlayersDetailsViews.as_view(), name='player_details'),
    path('players/<str:team_type>/<slug:slug>/<int:start_year>', PlayersDetailsViews.as_view(), name='player_details_season'),
    path('players/<str:team_type>/<slug:slug>/<int:start_year>/<slug:competitions_slug>', PlayersDetailsViews.as_view(), name='player_details_season_competition'),
]