from django.db import models
from django.conf import settings
from publications.models import Section
from django.utils.translation import gettext_lazy as _

class SectionEditProposal(models.Model):
    section = models.ForeignKey(Section, related_name='proposals', on_delete=models.CASCADE, verbose_name="بخش")
    proposed_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, verbose_name="پیشنهاددهنده")
    proposed_content = models.TextField(verbose_name="محتوای پیشنهادی")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ایجاد")
    is_approved = models.BooleanField(null=True, blank=True, verbose_name="تأیید شده")
    is_reviewed = models.BooleanField(default=False, verbose_name="بررسی شده")
    review_comment = models.TextField(blank=True, null=True, verbose_name="نظر مدیر")
    is_review_in_progress = models.BooleanField(default=False, verbose_name="در حال بررسی")
    reviewed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='reviewed_proposals',
        verbose_name="بررسی‌کننده"
    )

    def __str__(self):
        return f"پیشنهاد ویرایش - {self.section}"

    class Meta:
        verbose_name = "پیشنهاد ویرایش"
        verbose_name_plural = "پیشنهادهای ویرایش"



class ProposalComment(models.Model):
    proposal = models.ForeignKey('SectionEditProposal', related_name='comments', on_delete=models.CASCADE, verbose_name="پیشنهاد")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name="کاربر")
    text = models.TextField(verbose_name="متن نظر")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ثبت")

    def __str__(self):
        return f"نظر روی پیشنهاد توسط {self.user.username}"

    class Meta:
        verbose_name = "نظر روی پیشنهاد"
        verbose_name_plural = "نظرات روی پیشنهاد"
