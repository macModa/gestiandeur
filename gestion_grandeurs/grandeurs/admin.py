from django.contrib import admin
from .models import Grandeur, Mesure


@admin.register(Grandeur)
class GrandeurAdmin(admin.ModelAdmin):
    list_display = ('name', 'unit', 'created_at')
    search_fields = ('name', 'unit')


@admin.register(Mesure)
class MesureAdmin(admin.ModelAdmin):
    list_display = ('grandeur', 'value', 'department', 'timestamp')
    list_filter = ('grandeur', 'department', 'timestamp')
    search_fields = ('department',)
    date_hierarchy = 'timestamp'
