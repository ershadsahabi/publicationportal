from django.contrib import admin
from .models import SectionVersion

@admin.register(SectionVersion)
class SectionVersionAdmin(admin.ModelAdmin):
    list_display = ('section', 'version_number', 'merged_by', 'created_at')
    list_filter = ('section__chapter__publication',)
    search_fields = ('section__title',)
    ordering = ('-created_at',)
