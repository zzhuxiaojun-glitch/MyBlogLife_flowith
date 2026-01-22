from django.urls import path
from . import views

app_name = "ink"

urlpatterns = [
    path("ink/", views.ink_list, name="list"),
    path("ink/<int:pk>/", views.ink_detail, name="detail"),     #
]
