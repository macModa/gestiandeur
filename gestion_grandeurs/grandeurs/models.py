"""
Models for sensor measurements (grandeurs/mesures).
Optional: Can be used if you want local database storage in addition to Firebase.
"""

from django.db import models
from django.utils import timezone


class Grandeur(models.Model):
    """
    Represents a physical quantity being measured (e.g., temperature, humidity).
    """
    name = models.CharField(max_length=100)
    unit = models.CharField(max_length=20)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Grandeur"
        verbose_name_plural = "Grandeurs"
    
    def __str__(self):
        return f"{self.name} ({self.unit})"


class Mesure(models.Model):
    """
    Represents a measurement reading from a sensor.
    """
    grandeur = models.ForeignKey(Grandeur, on_delete=models.CASCADE, related_name='mesures')
    value = models.FloatField()
    department = models.CharField(max_length=100, blank=True)
    timestamp = models.DateTimeField(default=timezone.now)
    metadata = models.JSONField(null=True, blank=True)
    
    class Meta:
        verbose_name = "Mesure"
        verbose_name_plural = "Mesures"
        ordering = ['-timestamp']
    
    def __str__(self):
        return f"{self.grandeur.name}: {self.value} {self.grandeur.unit} at {self.timestamp}"
