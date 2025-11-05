"""
URL configuration for gestion_grandeurs project.
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('dashboard/', include('dashboard.urls')),
    path('', include('website.urls')),
    path('api/', include('webapi.urls')),
]
