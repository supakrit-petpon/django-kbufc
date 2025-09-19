
from datetime import datetime
from django.views.generic import TemplateView

from app_news.models import News
from app_matchs.models import Match
# Create your views here.
class HomeView(TemplateView):
    template_name = "app_general/home.html"

    def get_context_data(self, **kwargs):
        def get_filtered_matches():
            # กำหนดวันและเวลาปัจจุบัน
            now = datetime.now()

            # 1. ดึงแมตช์ที่ผ่านมาแล้ว 1 แมตช์ล่าสุด
            try:
                past_match = Match.objects.filter(
                    match_datetime__lt=now
                ).order_by('-match_datetime').first()
            except Match.DoesNotExist:
                past_match = None

            # 2. ดึงแมตช์ที่จะเกิดขึ้นในอนาคต (รวมวันนี้) 2 แมตช์ล่าสุด
            future_matches = Match.objects.filter(
                match_datetime__gte=now
            ).order_by('match_datetime')[:2]

            # 3. รวมชุดข้อมูลเข้าด้วยกัน
            final_matches = []
            if past_match:
                final_matches.append(past_match)

            final_matches += list(future_matches)

            return final_matches
        
        context = super().get_context_data(**kwargs)
        context["news_list"] = News.objects.order_by("-created_at")[:6]
        context["matches"] = get_filtered_matches()
        
        return context
    
class AboutView(TemplateView):
    template_name = "app_general/about.html"