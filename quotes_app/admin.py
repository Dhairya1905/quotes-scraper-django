"""
Django admin configuration for quotes_app.
"""

from django.contrib import admin
from .models import Quote


@admin.register(Quote)
class QuoteAdmin(admin.ModelAdmin):
    list_display = ('quote', 'author', 'tags', 'author_profile', 'created_at')
    list_filter = ('author', 'created_at')
    search_fields = ('quote', 'author', 'tags')
    readonly_fields = ('created_at', 'updated_at')
