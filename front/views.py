from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt

# vendedores de ejemplo
lista_vendedores = [
    {"nombre": "Mario"},
    {"nombre": "Luis"},
    {"nombre": "Paco"},
]

# Create your views here.
def index(request):
    return HttpResponse("Hola Mundo!")

@csrf_exempt
def vendedores(request):
    context = {"lista_vendedores": lista_vendedores}
    return render(request, "front/vendedores.html", context)
