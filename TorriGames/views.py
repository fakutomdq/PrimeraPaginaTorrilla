from django.shortcuts import render, redirect
from .models import Juego

def TorriGames(request):
    juegos = Juego.objects.all()
    return render(request, 'inicio.html', {'juegos': juegos})

def agregar_juegos(request):
    if request.method == 'POST':
        Juego.objects.create(
            Nombre=request.POST.get('Nombre'),
            Genero=request.POST.get('Genero'),
            Lanzamiento=request.POST.get('Lanzamiento'),
            Guia=request.POST.get('Guia')
        )
        return redirect('/')
    return render(request, 'agregar_juegos.html')