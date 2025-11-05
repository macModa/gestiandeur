"""
Website views for public-facing pages.
"""

from django.shortcuts import render


def home_view(request):
    """
    Home page view.
    """
    return render(request, 'website/home.html')
