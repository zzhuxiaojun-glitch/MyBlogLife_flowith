from django.shortcuts import render
from .models import Friend

def friend_list(request):
    friends = Friend.objects.order_by("-updated_at", "name")
    return render(request, "friend_z/friend_list.html", {"friends": friends})
