from django.urls import path
from .views import NewsDetailsView, NewsViews, load_more_news

urlpatterns = [
    path('', NewsViews.as_view(), name="news"),
    path('details/<int:pk>', NewsDetailsView.as_view(), name="news_detail"),
    path("load-more-news/", load_more_news, name="load_more_news"),
    path('<str:team_type>', NewsViews.as_view(), name="new_team_type"),
]