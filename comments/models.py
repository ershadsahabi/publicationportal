from django.db import models
from django.conf import settings
from publications.models import Section
from django.utils.translation import gettext_lazy as _

class Comment(models.Model):
    section = models.ForeignKey(Section, related_name='comments', on_delete=models.CASCADE, verbose_name="بخش")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name="کاربر")
    text = models.TextField(verbose_name="متن نظر")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ثبت")

    def __str__(self):
        return f"کامنت توسط {self.user.username}"

    class Meta:
        verbose_name = "نظر"
        verbose_name_plural = "نظرات"
