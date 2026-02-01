from django.shortcuts import render
from django.conf import settings

def mapa_bibliotecas(request):
    """
    Vista que muestra el mapa de bibliotecas
    """
    return render(request, 'libros/mapa.html',{
        'api_key':settings.GOOGLE_MAPS_API_KEY
    })