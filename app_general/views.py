from django.http import HttpRequest
from django.views.generic import TemplateView

# Create your views here.
class Home(TemplateView):
    template_name = "app_general/home.html"