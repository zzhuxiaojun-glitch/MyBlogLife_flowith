
# def ink_list(request):
#     return render(request, "ink/list.html")
#
# def ink_detail(request, pk: int):
#     return render(request, "ink/detail.html", {"pk": pk})


from django.shortcuts import render, get_object_or_404
from .models import InkPost
# 这个是【没分2个板块、全都上传文件到页面】的版本
# def ink_list(request):
#     posts = InkPost.objects.all()
#     return render(request, "ink/list.html", {"posts": posts})

from .models import InkPost

def ink_list(request):
    # 【InkPost】在models.py里，含义是【post文章的 类】
    # ▼分2个板块分别posts文章，并ink/list页面每个板块最多po出5条。
    MAX_PER_SECTION = 5
    it_posts = InkPost.objects.filter(section=InkPost.Section.IT) [:MAX_PER_SECTION]    # 过滤除了"IT" section的文章
    life_posts = InkPost.objects.filter(section=InkPost.Section.LIFE) [:MAX_PER_SECTION]  # 过滤除了"LIFE" section的文章
    mushi_posts = InkPost.objects.filter(section=InkPost.Section.MUSHI) [:MAX_PER_SECTION]
    creature_posts = InkPost.objects.filter(section=InkPost.Section.CREATURE) [:MAX_PER_SECTION]
    ### ↑ 用【xxx_posts】，就能调用【表InkPost】里存的【数据(即，文件和url等)】。  ###

    # ▼这个 list.html 之所以能工作，必须保证 ink/views.py 是【分组传参】的版本。
    return render(request, "ink/list.html", {
        "it_posts": it_posts,   # 在 html模板 中可通过 {{ it_posts }} 访问 这里定义的【InkPost/it_posts】
        "life_posts": life_posts,   # 在 html模板 中可通过 {{ life_posts }} 访问 这里定义的【InkPost/life_posts】
        "mushi_posts": mushi_posts,
        "creature_posts": creature_posts,
    })


def ink_detail(request, pk: int):
    post = get_object_or_404(InkPost, pk=pk)
    return render(request, "ink/detail.html", {"post": post})





