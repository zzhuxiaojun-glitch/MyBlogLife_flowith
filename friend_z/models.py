from django.db import models

class Friend(models.Model):
    name = models.CharField(max_length=50)
    pixel_avatar = models.ImageField(upload_to="friends/pixel/", blank=True, null=True)
    intro = models.TextField(blank=True)

    hobby_tags = models.JSONField(default=list, blank=True)
    personality_tags = models.JSONField(default=list, blank=True)

    # ✅ 可扩展属性字典
    stats = models.JSONField(default=dict, blank=True)
    # 例：{"HP": 120, "MP": 30, "Luck": 8, "ATK": 15}

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
