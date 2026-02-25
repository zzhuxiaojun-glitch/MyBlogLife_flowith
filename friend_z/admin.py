
# from django.contrib import admin
# from .models import Friend
#
# @admin.register(Friend)
# class FriendAdmin(admin.ModelAdmin):
#     list_display = ("name", "power", "agility", "intelligence", "charm", "updated_at")
#     search_fields = ("name",)


# from django.contrib import admin
# from .models import Friend
#
# @admin.register(Friend)
# class FriendAdmin(admin.ModelAdmin):
#     list_display = ("id", "name")  # 先保证能跑起来


# from django.contrib import admin
# from .models import Friend
#
# @admin.register(Friend)
# class FriendAdmin(admin.ModelAdmin):
#     list_display = ("id", "name", "power", "agility", "intelligence", "charm")
#
#     def power(self, obj): return obj.stats.get("power", 0)
#     def agility(self, obj): return obj.stats.get("agility", 0)
#     def intelligence(self, obj): return obj.stats.get("intelligence", 0)
#     def charm(self, obj): return obj.stats.get("charm", 0)
#
#     power.admin_order_field = "stats"
#     agility.admin_order_field = "stats"
#     intelligence.admin_order_field = "stats"
#     charm.admin_order_field = "stats"



from django.contrib import admin
from .models import Friend

def stat(obj, key, default=0):
    s = obj.stats or {}
    # 同时兼容大小写（临时救急）
    return s.get(key) or s.get(key.upper()) or s.get(key.lower()) or default

@admin.register(Friend)
class FriendAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "power", "agility", "intelligence", "charm")

    def power(self, obj): return stat(obj, "power")
    def agility(self, obj): return stat(obj, "agility")   # 注意你现在填的是 ABILITY
    def intelligence(self, obj): return stat(obj, "intelligence")
    def charm(self, obj): return stat(obj, "charm")

