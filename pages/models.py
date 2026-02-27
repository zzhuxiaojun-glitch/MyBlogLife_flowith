from django.db import models

class PageAsset(models.Model):
    key = models.CharField("用途键名", max_length=100, unique=True, help_text="例如: home_banner, home_kitchen")
    image = models.ImageField("图片", upload_to="pages/assets/")
    alt_text = models.CharField("替代文本", max_length=200, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "页面资源"
        verbose_name_plural = "页面资源"

    def __str__(self):
        return f"{self.key} - {self.alt_text or '无描述'}"
