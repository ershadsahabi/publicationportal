from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.translation import gettext_lazy as _

class CustomUser(AbstractUser):
    ROLE_CHOICES = [
        ('admin', 'مدیر'),
        ('editor', 'ویراستار'),
    ]
    role = models.CharField(_("نقش"), max_length=20, choices=ROLE_CHOICES, default='editor')
    full_name = models.CharField(_("نام کامل"), max_length=255, blank=True)

    def is_admin(self):
        return self.role == 'admin'

    def is_editor(self):
        return self.role == 'editor'

    def __str__(self):
        return self.username

    class Meta:
        verbose_name = "کاربر"
        verbose_name_plural = "کاربران"
