"""
WSGI config for gestion_grandeurs project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'gestion_grandeurs.settings')

application = get_wsgi_application()
