from django.shortcuts import render, get_object_or_404
from .models import Inmueble

def lista_inmuebles(request):
    inmuebles = Inmueble.objects.all()

    return render(request, 'portal/lista.html', {
        'inmuebles': inmuebles
    })


def detalle_inmueble(request, id):
    inmueble = get_object_or_404(Inmueble, id=id)

    return render(request, 'portal/detalle.html', {
        'inmueble': inmueble
    })