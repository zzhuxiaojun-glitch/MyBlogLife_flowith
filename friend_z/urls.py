from django.urls import path
from . import views

app_name = "friend_z"

urlpatterns = [
    path("", views.friend_list, name="list"),
]
