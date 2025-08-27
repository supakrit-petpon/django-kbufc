from django.urls import path
from .views import NewsDetailsView, NewsMenView, NewsViews, NewsWomanView, load_more_news

urlpatterns = [
    path('', NewsViews.as_view(), name="news"),
    path('men/', NewsMenView.as_view(), name="news_men"),
    path('woman/', NewsWomanView.as_view(), name="news_woman"),
    path('<int:pk>', NewsDetailsView.as_view(), name="news_detail"),
    path("load-more-news/", load_more_news, name="load_more_news"),
]