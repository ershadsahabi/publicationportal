# accounts/admin_root.py

from django.contrib.admin import AdminSite
from django.utils.translation import gettext_lazy as _
from django.contrib.auth.models import Group
from django.contrib.auth.admin import UserAdmin
from django.contrib import admin

from accounts.models import CustomUser
from comments.models import Comment
from proposals.models import SectionEditProposal
from publications.models import (
    Publication, Chapter, Section,
    DetailImage, DataTable, SectionLock
)
from versions.models import SectionVersion

from references.models import Reference, SectionReference, ProposalReference
from references.admin import ReferenceAdmin, SectionReferenceAdmin, ProposalReferenceAdmin
from references.admin import SectionReferenceInline


class PersianAdminSite(AdminSite):
    site_header = "💼 پنل مدیریت نشریات"
    site_title = "مدیریت سیستم"
    index_title = "خوش آمدید به پنل مدیریت"
    site_url = "/"

admin_root = PersianAdminSite(name='persian_admin')

# ثبت مدل‌های اصلی
admin_root.register(Group)
admin_root.register(CustomUser, UserAdmin)

# ثبت سایر مدل‌ها با ModelAdmin پیش‌فرض یا سفارشی

# Comments
@admin.register(Comment, site=admin_root)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('section', 'user', 'created_at')
    search_fields = ('text', 'user__username', 'section__title')
    list_filter = ('section__chapter__publication',)

# Proposals
@admin.register(SectionEditProposal, site=admin_root)
class ProposalAdmin(admin.ModelAdmin):
    list_display = ('section', 'proposed_by', 'is_approved', 'is_reviewed', 'created_at')
    list_filter = ('is_approved', 'is_reviewed', 'section__chapter__publication')
    search_fields = ('section__title', 'proposed_by__username')

# Publications
@admin.register(Publication, site=admin_root)
class PublicationAdmin(admin.ModelAdmin):
    list_display = ('title', 'code', 'year', 'created_by', 'created_at')
    search_fields = ('title', 'code')

@admin.register(Chapter, site=admin_root)
class ChapterAdmin(admin.ModelAdmin):
    list_display = ('publication', 'number', 'title')
    list_filter = ('publication',)



@admin.register(Section, site=admin_root)
class SectionAdmin(admin.ModelAdmin):
    list_display = ('chapter', 'number', 'title')
    list_filter = ('chapter__publication',)
    search_fields = ('title',)
    inlines = [SectionReferenceInline]  # این خط اضافه بشه


@admin.register(DetailImage, site=admin_root)
class DetailImageAdmin(admin.ModelAdmin):
    list_display = ('section', 'title', 'uploaded_by', 'uploaded_at')
    list_filter = ('section__chapter__publication',)

@admin.register(DataTable, site=admin_root)
class DataTableAdmin(admin.ModelAdmin):
    list_display = ('section', 'title', 'uploaded_by', 'uploaded_at')
    list_filter = ('section__chapter__publication',)

@admin.register(SectionLock, site=admin_root)
class SectionLockAdmin(admin.ModelAdmin):
    list_display = ('section', 'locked_by', 'locked_at')

# Versions
@admin.register(SectionVersion, site=admin_root)
class SectionVersionAdmin(admin.ModelAdmin):
    list_display = ('section', 'version_number', 'merged_by', 'created_at')
    list_filter = ('section__chapter__publication',)
    search_fields = ('section__title',)



admin_root.register(Reference, ReferenceAdmin)
admin_root.register(SectionReference, SectionReferenceAdmin)
admin_root.register(ProposalReference, ProposalReferenceAdmin)
