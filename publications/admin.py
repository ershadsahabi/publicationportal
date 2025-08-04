from django.contrib import admin
from .models import Publication, Chapter, Section, DetailImage, DataTable, SectionLock

@admin.register(Publication)
class PublicationAdmin(admin.ModelAdmin):
    list_display = ('title', 'code', 'year', 'created_by', 'created_at')
    search_fields = ('title', 'code')
    ordering = ('-created_at',)

@admin.register(Chapter)
class ChapterAdmin(admin.ModelAdmin):
    list_display = ('publication', 'number', 'title')
    list_filter = ('publication',)
    ordering = ('publication', 'number')

@admin.register(Section)
class SectionAdmin(admin.ModelAdmin):
    list_display = ('chapter', 'number', 'title')
    search_fields = ('title',)
    list_filter = ('chapter__publication',)
    ordering = ('chapter', 'number')

@admin.register(DetailImage)
class DetailImageAdmin(admin.ModelAdmin):
    list_display = ('section', 'title', 'uploaded_by', 'uploaded_at')
    list_filter = ('section__chapter__publication',)
    ordering = ('-uploaded_at',)

@admin.register(DataTable)
class DataTableAdmin(admin.ModelAdmin):
    list_display = ('section', 'title', 'uploaded_by', 'uploaded_at')
    list_filter = ('section__chapter__publication',)
    ordering = ('-uploaded_at',)

@admin.register(SectionLock)
class SectionLockAdmin(admin.ModelAdmin):
    list_display = ('section', 'locked_by', 'locked_at')
    ordering = ('-locked_at',)

