"""
ASGI config for gestion_grandeurs project.
Handles HTTP, MQTT, and WebSocket protocols.
"""

import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'gestion_grandeurs.settings')
django.setup()

from channels.routing import ProtocolTypeRouter, URLRouter
from channels.security.websocket import AllowedHostsOriginValidator
from channels.auth import AuthMiddlewareStack
from django.core.asgi import get_asgi_application
from mqtt_topics.consumers import GrandeurMqttConsumer
from dashboard.routing import websocket_urlpatterns

application = ProtocolTypeRouter({
    "http": get_asgi_application(),
    "mqtt": GrandeurMqttConsumer.as_asgi(),
    "websocket": AllowedHostsOriginValidator(
        AuthMiddlewareStack(
            URLRouter(websocket_urlpatterns)
        )
    ),
})
