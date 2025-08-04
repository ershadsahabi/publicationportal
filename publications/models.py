from django.db import models
from django.conf import settings
from django.utils.translation import gettext_lazy as _

class Publication(models.Model):
    title = models.CharField(max_length=255, verbose_name="عنوان")
    code = models.CharField(max_length=50, verbose_name="کد")
    year = models.PositiveIntegerField(verbose_name="سال")
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, verbose_name="ایجادکننده")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ایجاد")

    def ordered_chapters(self):
        return self.chapters.order_by('number')


    def __str__(self):
        return f"{self.title} ({self.code})"

    class Meta:
        verbose_name = "نشریه"
        verbose_name_plural = "نشریات"

class Chapter(models.Model):
    publication = models.ForeignKey(Publication, related_name='chapters', on_delete=models.CASCADE, verbose_name="نشریه")
    number = models.PositiveIntegerField(verbose_name="شماره فصل")
    title = models.CharField(max_length=255, verbose_name="عنوان")

    def ordered_sections(self):
        return self.sections.order_by('number')


    def __str__(self):
        return f"{self.publication.code} - فصل {self.number}: {self.title}"

    class Meta:
        verbose_name = "فصل"
        verbose_name_plural = "فصل‌ها"

class Section(models.Model):
    chapter = models.ForeignKey(Chapter, related_name='sections', on_delete=models.CASCADE, verbose_name="فصل")
    parent = models.ForeignKey('self', null=True, blank=True, related_name='children', on_delete=models.CASCADE, verbose_name="بخش والد")
    number = models.CharField(max_length=10, verbose_name="شماره بخش")
    title = models.CharField(max_length=255, verbose_name="عنوان")
    current_content = models.TextField(blank=True, verbose_name="محتوای فعلی")

    def __str__(self):
        return f"بخش {self.number}: {self.title}"

    class Meta:
        verbose_name = "بخش"
        verbose_name_plural = "بخش‌ها"


class DetailImage(models.Model):
    section = models.ForeignKey(Section, related_name='detail_images', on_delete=models.CASCADE, verbose_name="بخش")
    title = models.CharField(max_length=255, verbose_name="عنوان")
    image = models.ImageField(upload_to='details/', verbose_name="تصویر")
    description = models.TextField(blank=True, verbose_name="توضیح")
    uploaded_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, verbose_name="بارگذاری‌کننده")
    uploaded_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ بارگذاری")

    class Meta:
        verbose_name = "تصویر جزئیات"
        verbose_name_plural = "تصاویر جزئیات"

class DataTable(models.Model):
    section = models.ForeignKey(Section, related_name='data_tables', on_delete=models.CASCADE, verbose_name="بخش")
    title = models.CharField(max_length=255, verbose_name="عنوان")
    content = models.TextField(verbose_name="محتوا", help_text="HTML یا Markdown مجاز است.")
    uploaded_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, verbose_name="بارگذاری‌کننده")
    uploaded_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ بارگذاری")

    class Meta:
        verbose_name = "جدول داده"
        verbose_name_plural = "جداول داده"

class SectionLock(models.Model):
    section = models.OneToOneField('Section', on_delete=models.CASCADE, related_name='lock', verbose_name="بخش")
    locked_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name="قفل‌شده توسط")
    locked_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ قفل")

    def __str__(self):
        return f"{self.section} قفل شده توسط {self.locked_by}"

    class Meta:
        verbose_name = "قفل بخش"
        verbose_name_plural = "قفل‌های بخش"
