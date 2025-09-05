from django.urls import path

from app_matchs.views import MatchViews

urlpatterns = [
    path('<int:pk>', MatchViews.as_view(), name='match'),
]