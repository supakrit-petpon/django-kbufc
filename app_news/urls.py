from django.urls import path
from .views import NewsDetailsView, NewsMenView, NewsViews, NewsWomanView

urlpatterns = [
    path('', NewsViews.as_view(), name="news"),
    path('men/', NewsMenView.as_view(), name="men"),
    path('woman/', NewsWomanView.as_view(), name="woman"),
    path('<int:pk>', NewsDetailsView.as_view(), name="news_detail")
]