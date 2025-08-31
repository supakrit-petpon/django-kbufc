from django.urls import path

from app_fixtures.views import FixturesViews, FixturesCompetitionsViews

urlpatterns = [
    path('<str:team_type>/<int:start_year>/', FixturesViews.as_view(), name='fixtures'),
    path('<str:team_type>/<int:start_year>/<slug:competitions_slug>', FixturesCompetitionsViews.as_view(), name='fixtures_competition'),
]