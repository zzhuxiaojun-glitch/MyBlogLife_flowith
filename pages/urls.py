from django.urls import path
from . import views

app_name = "pages"

urlpatterns = [
    path("", views.home, name="home"),
    path("gallery/", views.gallery, name="gallery"),
    path("resources/", views.resources, name="resources"),
    path("about/", views.about, name="about"),
]
