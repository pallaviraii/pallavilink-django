from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import F
from .models import ShortURL

def home(request):
    short_link = None
    if request.method == "POST":
        url = request.POST.get("original_url")
        obj = ShortURL.objects.create(original_url=url)
        short_link = request.build_absolute_uri(f"/{obj.short_code}/")
    return render(request, "home.html", {"short_link": short_link})

def redirect_url(request, code):
    obj = get_object_or_404(ShortURL, short_code=code)
    ShortURL.objects.filter(pk=obj.pk).update(clicks=F("clicks") + 1)
    return redirect(obj.original_url)

def dashboard(request):
    links = ShortURL.objects.order_by("-created_at")
    return render(request, "dashboard.html", {"links": links})