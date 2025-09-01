from django.urls import path

from app_results.views import ResultsCompetitionsViews, ResultsViews

urlpatterns = [
    path('<str:team_type>/<int:start_year>/', ResultsViews.as_view(), name='results'),
    path('<str:team_type>/<int:start_year>/<slug:competitions_slug>', ResultsCompetitionsViews.as_view(), name='results_competition'),
]