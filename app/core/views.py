from django.shortcuts import render

def home(request):
    return render(request, "core/home.html")

def sample(request):
    return render(request, "core/sample.html")

from django.shortcuts import render
from django.views.generic.base import TemplateView
class HomePageView(TemplateView):
    template_name = "core/home.html"
class SamplePageView(TemplateView):
    template_name = "core/sample.html"
