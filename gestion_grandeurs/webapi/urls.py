"""
Web API URL Configuration
"""

from django.urls import path
from . import views

app_name = 'webapi'

urlpatterns = [
    path('readings/', views.recent_readings_api, name='recent_readings'),
    path('health/', views.health_check, name='health_check'),
]
