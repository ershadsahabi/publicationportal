from django.contrib import admin
from .models import Comment

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('section', 'user', 'created_at')
    search_fields = ('text', 'user__username', 'section__title')
    list_filter = ('section__chapter__publication', 'created_at')
    ordering = ('-created_at',)
