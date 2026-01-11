"""
URL configuration for quotes_app.
"""

from django.urls import path
from . import views

app_name = 'quotes_app'

urlpatterns = [
    path('', views.quote_list, name='quote_list'),
]
