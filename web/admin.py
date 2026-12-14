from django.contrib import admin

from .models import Proyecto

admin.site.site_header = admin.site.site_title = 'Cande'
admin.site.index_title = 'Panel de administración'


@admin.register(Proyecto)
class ProyectoAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'tecnologias', 'destacado', 'publicado', 'orden')
    list_editable = ('destacado', 'publicado', 'orden')
    list_filter = ('destacado', 'publicado')
    search_fields = ('titulo', 'resumen', 'tecnologias')
