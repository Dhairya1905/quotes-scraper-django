"""
Django views for the quotes application.
"""

from django.shortcuts import render
from .models import Quote


def quote_list(request):
    """Display all quotes from the database."""
    quotes = Quote.objects.all()
    
    context = {
        'quotes': quotes,
        'total_quotes': quotes.count()
    }
    
    return render(request, 'quotes_app/quote_list.html', context)
