"""
Django models for the quotes application.
"""

from django.db import models


class Quote(models.Model):
    """Model to store scraped quotes."""
    
    quote = models.TextField(unique=True, db_index=True)
    author = models.CharField(max_length=200)
    tags = models.TextField(blank=True, null=True)
    author_profile = models.URLField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Quote'
        verbose_name_plural = 'Quotes'
    
    def __str__(self):
        return f"{self.author}: {self.quote[:50]}..."
    
    def get_tags_list(self):
        """Return tags as a list."""
        if self.tags:
            return [tag.strip() for tag in self.tags.split(',')]
        return []
