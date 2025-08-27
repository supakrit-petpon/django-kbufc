
from django.views.generic import TemplateView
from .models import News
from django.views.generic.detail import DetailView
from django.core.paginator import Paginator, EmptyPage
from django.http import JsonResponse

def load_more_news(request):
    page = int(request.GET.get("page", 1))
    if request.path == '/news/load-more-news/':
        news_queryset = News.objects.order_by("-created_at")
    elif request.path == '/news/men/load-more-news/':
        news_queryset = News.objects.filter(news_team_type='men').order_by("-created_at")
    elif request.path == '/news/woman/load-more-news/':
        news_queryset = News.objects.filter(news_team_type='woman').order_by("-created_at")
    else:
        news_queryset = News.objects.none()

    paginator = Paginator(news_queryset, 16)

    try:
        page_obj = paginator.page(page)
    except EmptyPage:
        return JsonResponse({"news": [], "has_next": False})

    data = []
    for news in page_obj:
        data.append({
            "id": news.id,
            "title": news.title,
            "sub_title": news.sub_title,
            "description": news.description,
            "image": news.image.url if news.image else "",
            "created_at": news.created_at.strftime("%Y-%m-%d %H:%M:%S"),
            "news_team_type": news.news_team_type
        })

    return JsonResponse({"news": data, "has_next": page_obj.has_next()})

#News Listing
class NewsViews(TemplateView):
    template_name = "app_news/news.html"
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        qs_news_list = News.objects.order_by("-created_at")
        paginator = Paginator(qs_news_list, 16)
        page_obj = paginator.page(1)

        context["news_list"] = page_obj
        context["has_next"] = page_obj.has_next()
        context["news_team_type"] = News.TEAM_TYPE
        return context
    
class NewsMenView(TemplateView):
    template_name = 'app_news/news_men.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        qs_news_list = News.objects.filter(news_team_type='men').order_by("-created_at")
        paginator = Paginator(qs_news_list, 16)
        page_obj = paginator.page(1)

        context["news_list"] = page_obj
        context["has_next"] = page_obj.has_next()
        context["news_team_type"] = News.TEAM_TYPE
        return context
    
class NewsWomanView(TemplateView):
    template_name = 'app_news/news_woman.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        qs_news_list = News.objects.filter(news_team_type='woman').order_by("-created_at")
        paginator = Paginator(qs_news_list, 16)
        page_obj = paginator.page(1)

        context["news_list"] = page_obj
        context["has_next"] = page_obj.has_next()
        context["news_team_type"] = News.TEAM_TYPE
        return context


#News Details
class NewsDetailsView(DetailView):
    model = News
    template_name = 'app_news/news_detail.html'
    context_object_name = 'news'