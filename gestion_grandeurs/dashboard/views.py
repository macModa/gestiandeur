"""
Dashboard views for rendering real-time sensor data visualization.
"""

from django.shortcuts import render


def dashboard_view(request):
    """
    Render the main dashboard page with WebSocket client.
    """
    return render(request, 'dashboard/dashboard.html')
