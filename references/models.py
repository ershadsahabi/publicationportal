from django.db import models
from django.conf import settings
from publications.models import Section
from proposals.models import SectionEditProposal
from django.utils.translation import gettext_lazy as _

class Reference(models.Model):
    title = models.CharField(_("عنوان"), max_length=255)
    author = models.CharField(_("نویسنده"), max_length=255, blank=True)
    year = models.CharField(_("سال"), max_length=10, blank=True)
    publisher = models.CharField(_("ناشر"), max_length=255, blank=True)
    link = models.URLField(_("لینک"), blank=True)
    added_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, verbose_name="افزوده‌شده توسط")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ایجاد")

    def __str__(self):
        return f"{self.title} ({self.author})"

    class Meta:
        verbose_name = "مرجع"
        verbose_name_plural = "مراجع"


class SectionReference(models.Model):
    section = models.ForeignKey(Section, on_delete=models.CASCADE, related_name='references', verbose_name="بخش")
    reference = models.ForeignKey(Reference, on_delete=models.CASCADE, verbose_name="مرجع")

    class Meta:
        verbose_name = "ارجاع در بخش"
        verbose_name_plural = "ارجاعات در بخش"
        unique_together = ('section', 'reference')


class ProposalReference(models.Model):
    proposal = models.ForeignKey(SectionEditProposal, on_delete=models.CASCADE, related_name='references', verbose_name="پیشنهاد ویرایش")
    reference = models.ForeignKey(Reference, on_delete=models.CASCADE, verbose_name="مرجع")
    note = models.TextField(blank=True, null=True, verbose_name="توضیح")

    class Meta:
        verbose_name = "ارجاع در پیشنهاد"
        verbose_name_plural = "ارجاعات در پیشنهاد"
        unique_together = ('proposal', 'reference', 'note')
