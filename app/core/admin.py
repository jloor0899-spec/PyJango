from django.contrib import admin
from .models import Pais, Estudiante

@admin.register(Estudiante)
class EstudianteAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'email', 'pais', 'fecha_registro')
    search_fields = ('nombre', 'email')
    list_filter = ('pais',)

@admin.register(Pais)
class PaisAdmin(admin.ModelAdmin):
    list_display = ('nombre',)