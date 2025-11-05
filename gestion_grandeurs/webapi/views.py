"""
REST API views for sensor data.
"""

from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from persistence.persistence_engine import get_recent_readings
import json


@require_http_methods(["GET"])
def recent_readings_api(request):
    """
    API endpoint to get recent sensor readings.
    GET /api/readings/?limit=10
    """
    limit = int(request.GET.get('limit', 10))
    readings = get_recent_readings(limit=limit)
    
    return JsonResponse({
        'success': True,
        'count': len(readings),
        'data': readings
    })


@require_http_methods(["GET"])
def health_check(request):
    """
    Health check endpoint.
    GET /api/health/
    """
    return JsonResponse({
        'status': 'healthy',
        'service': 'IoT Sensor API'
    })
