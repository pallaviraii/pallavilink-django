from django.contrib import admin
from django.urls import path
from links import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("<str:code>/", views.redirect_url, name="redirect"),  # keep LAST
]