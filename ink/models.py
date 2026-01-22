from django.db import models
from django.core.validators import FileExtensionValidator

# 家人们这里就是用orm来操作的【数据库】！
"""
    Ink 文章 / 笔记（1.0）
    - 通过 Admin 创建
    - 可上传一个附件（doc/pdf/xls 等）
    """

class InkPost(models.Model):    # create TABLE InkPost

    # 【选择上传文件到哪个板块】————把上传的文件【分进n个板块】
    class Section(models.TextChoices):
        IT = "IT", "IT 学习笔记"
        LIFE = "LIFE", "随笔"
        MUSHI = "MUSHI","【原创世界观】虫铸巴别塔"
        # 解释：
        #  IT        : 在代码中使用的【常量名】（如 Section.IT）
        #  "IT"      : 实际【存储在数据库中的值】————value
        #  "IT 学习笔记"`: 在表单、admin后台中显示的友好名称————label

    section = models.CharField(  # db字段名：section
        max_length=10,  # 最大长度：10个字符
        choices=Section.choices,  # 可选值：来自Section类的choices
        default=Section.IT,  # 默认值：Section.IT
    )

    # db字段：标题 和 简介
    title = models.CharField(max_length=200)
    summary = models.TextField(blank=True)

    # db字段：附件 →✅上传文件（doc/pdf/excel等）
    attachment = models.FileField(
        upload_to="ink/attachments/",
        blank=True,
        null=True,
        validators=[
            FileExtensionValidator(
                allowed_extensions=[
                    # Word
                    "doc", "docx",
                    # PDF
                    "pdf",
                    # Excel
                    "xls", "xlsx",
                    # 你如果也想支持ppt/zip/图片等，后面再加
                ]
            )
        ],
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title
