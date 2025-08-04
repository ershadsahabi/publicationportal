from django.contrib import admin
from .models import Reference, SectionReference, ProposalReference

@admin.register(Reference)
class ReferenceAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'year', 'publisher', 'added_by')
    search_fields = ('title', 'author', 'publisher')


@admin.register(SectionReference)
class SectionReferenceAdmin(admin.ModelAdmin):
    list_display = ('section', 'reference')


@admin.register(ProposalReference)
class ProposalReferenceAdmin(admin.ModelAdmin):
    list_display = ('proposal', 'reference', 'note')



class SectionReferenceInline(admin.TabularInline):
    model = SectionReference
    extra = 1  # چند فرم خالی اضافه نمایش بده
