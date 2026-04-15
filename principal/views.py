from django.shortcuts import render
from .models import orgso

def main(request):

    organizaciones = orgso.objects.all()
    return render(request, 'principal/index.html', {'organizaciones': organizaciones})

def detalle(request, id):
    org = orgso.objects.get(id=id)
    return render(request, 'principal/detalle.html', {'org': org})