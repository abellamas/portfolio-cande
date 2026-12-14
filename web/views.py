from django.shortcuts import render

from .models import Proyecto


def inicio(request):
    return render(request, 'web/inicio.html', {'proyectos': Proyecto.objects.filter(publicado=True)})
