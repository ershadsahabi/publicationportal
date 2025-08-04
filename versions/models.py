from django.db import models
from django.conf import settings
from publications.models import Section
from django.utils.translation import gettext_lazy as _

class SectionVersion(models.Model):
    section = models.ForeignKey(Section, related_name='versions', on_delete=models.CASCADE, verbose_name="بخش")
    version_number = models.PositiveIntegerField(verbose_name="شماره نسخه")
    content = models.TextField(verbose_name="محتوا")
    merged_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, verbose_name="ادغام‌شده توسط")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ایجاد")

    def __str__(self):
        return f"نسخه {self.version_number} - {self.section}"

    class Meta:
        verbose_name = "نسخه بخش"
        verbose_name_plural = "نسخه‌های بخش"
