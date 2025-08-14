from django.views.generic import TemplateView

from app_news.models import News

# Create your views here.
class HomeView(TemplateView):
    template_name = "app_general/home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["news_list"] = News.objects.order_by("-created_at")[:8]
        return context
    