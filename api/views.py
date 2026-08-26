from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Vendedor

# Create your views here.
lista_vendedores = []
indices_vendedores = []
def index(request):
    return HttpResponse("Hola Mundo!")

@csrf_exempt
def vendedores(request):
    respuesta = {
        "version": "1.0",
        "metodo": request.method
    }
    mensaje = "Operacion no permitida"
    status = 405
    if request.method in ["POST", "PUT"]:
        # Crear un nuevo vendedor
        vendedor = Vendedor(
            nombre = request.POST.get("nombre", ""), 
            rut = request.POST.get("rut", ""), 
            )

        lista_vendedores.append(vendedor)
        # asegurarme de crear el indice
        indices_vendedores.append(vendedor.rut)
        mensaje = "Vendedor agregado"
        status = 200

    elif request.method == "GET":
        mensaje = "Consulta exitosa"
        respuesta["data"] = [vendedor.toJSON() for vendedor in lista_vendedores]
        status = 200

    respuesta["mensaje"] = mensaje

    return JsonResponse(respuesta, status = status)

@csrf_exempt
def detalles(request, rut):
    # buscar el indice del vendedor por su rut
    indice = indices_vendedores.index(rut)

    vendedor = lista_vendedores[indice] 
    return JsonResponse(vendedor.toJSON())