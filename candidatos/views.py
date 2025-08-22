from django.shortcuts import render
from .models import Candidato, Elecciones

# instanciando elecciones
elecciones = Elecciones()

# Create your views here.
def formulario(request):
    return render(request, 'candidatos/formulario.html')

def inscripcion(request):
    nombre = request.POST.get('nombre')
    apellido = request.POST.get('apellido')
    votos = 0
    # validaciones
    if nombre.strip()=="" or apellido.strip()=="":
        context = {'error': 'Campos vacios'}
        return render(request, 'candidatos/inscripcion.html', context)
    
    candidato = Candidato(nombre, apellido, votos)
    context = elecciones.inscribir(candidato)
    return render(request, 'candidatos/inscripcion.html', context)

def registro(request):
    nombre = request.POST.get('nombre')
    apellido = request.POST.get('apellido')
    if nombre.strip()=="" or apellido.strip()=="":
        context = {'error': 'Campos vacios'}
        return render(request, 'candidatos/registro.html', context)
    context = elecciones.registro(nombre, apellido)
    return render(request, 'candidatos/registro.html', context)

def resultados(request):
    if len(elecciones.lista) > 0:
        # Verificamos si hay candidtos para buscar al ganador
        ganador = elecciones.resultados()
        return render(request, 'candidatos/resultados.html', ganador)
    return render(request, 'candidatos/resultados.html', {'error': 'No hay candidatos'})

def votar(request):
    return render(request, 'candidatos/votar.html', {'candidatos': elecciones.lista})

def home(request):
    return render(request, 'candidatos/base.html')