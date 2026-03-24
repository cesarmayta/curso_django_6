from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Comentario
from .models import Inmueble

from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect

def login_view(request):

    if request.method == "POST":

        username = request.POST["username"]
        password = request.POST["password"]

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('/')

    return render(request, "portal/login.html")


def logout_view(request):
    logout(request)
    return redirect('/')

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
    
@login_required
def comentar_inmueble(request, id):

    inmueble = Inmueble.objects.get(id=id)

    if request.method == "POST":

        texto = request.POST["texto"]

        Comentario.objects.create(
            usuario=request.user,
            inmueble=inmueble,
            texto=texto
        )

        return redirect(f"/inmueble/{id}")

    return render(request,"portal/comentar.html",{
        "inmueble": inmueble
    })