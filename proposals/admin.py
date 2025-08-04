from django.contrib import admin
from .models import SectionEditProposal

@admin.register(SectionEditProposal)
class SectionEditProposalAdmin(admin.ModelAdmin):
    list_display = ('section', 'proposed_by', 'is_approved', 'is_reviewed', 'created_at')
    list_filter = ('is_approved', 'is_reviewed', 'section__chapter__publication')
    search_fields = ('section__title', 'proposed_by__username')
    ordering = ('-created_at',)
