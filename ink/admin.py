from django.contrib import admin

# Register your models here.

from django.contrib import admin
from .models import InkPost


@admin.register(InkPost)    # 这一行：1.注册模型 2.将下方类绑定到该模型
# 以下是【admin配置】
class InkPostAdmin(admin.ModelAdmin):
    list_display = ("title", "created_at", "updated_at")    # created_at（创建时间）；updated_at（更新时间）
    search_fields = ("title", "summary")    #摘要（summary）
    readonly_fields = ("created_at", "updated_at")
