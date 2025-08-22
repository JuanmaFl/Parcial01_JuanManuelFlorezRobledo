from django.shortcuts import render
from .forms import FlightForm
from django.shortcuts import redirect
from .models import Flight

from django.db.models import Avg

def home(request):
    return render(request, 'vuelos/home.html')


def registrar_vuelo(request):
    if request.method == 'POST':
        form = FlightForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = FlightForm()
    return render(request, 'vuelos/registrar.html', {'form': form})

def listar_vuelos(request):
    vuelos = Flight.objects.all().order_by('precio')
    return render(request, 'vuelos/listar.html', {'vuelos': vuelos})


def estadisticas_vuelos(request):
    nacionales = Flight.objects.filter(tipo='Nacional')
    internacionales = Flight.objects.filter(tipo='Internacional')
    promedio_nacional = nacionales.aggregate(Avg('precio'))['precio__avg'] or 0
    promedio_internacional = internacionales.aggregate(Avg('precio'))['precio__avg'] or 0
    context = {
        'nacionales': nacionales.count(),
        'internacionales': internacionales.count(),
        'promedio_nacional': round(promedio_nacional, 2),
        'promedio_internacional': round(promedio_internacional, 2)
    }
    return render(request, 'vuelos/estadisticas.html', context)