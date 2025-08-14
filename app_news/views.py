from django.shortcuts import render
from django.views.generic import TemplateView
from .models import News
from django.views.generic.detail import DetailView



#News Listing
class NewsViews(TemplateView):
    template_name = "app_news/news.html"
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['news_team_type'] = News.TEAM_TYPE
        context["news_list"] = News.objects.order_by("-created_at")
        return context
    
class NewsMenView(TemplateView):
    template_name = 'app_news/news_men.html'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['news_team_type'] = News.TEAM_TYPE
        context["news_list"] = News.objects.filter(news_team_type='men').order_by("-created_at")
        return context
    
class NewsWomanView(TemplateView):
    template_name = 'app_news/news_men.html'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['news_team_type'] = News.TEAM_TYPE
        context["news_list"] = News.objects.filter(news_team_type='woman').order_by("-created_at")
        return context


#News Details
class NewsDetailsView(DetailView):
    model = News
    template_name = 'app_news/news_detail.html'
    context_object_name = 'news'