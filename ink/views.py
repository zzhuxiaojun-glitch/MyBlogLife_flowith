from django.shortcuts import render

# Create your views here.

def ink_list(request):
    return render(request, "ink/list.html")

def ink_detail(request, pk: int):
    return render(request, "ink/detail.html", {"pk": pk})




