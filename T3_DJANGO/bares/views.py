from django.shortcuts import render
from django.http import HttpResponse, HttpResponseNotFound
from django.utils.html import escape

BARES = [
    {"id": 1, "nombre": "Casa Felipe", "barrio": "La Viña",
     "especialidad": "tortillitas de camarones", "precio": 18},
    {"id": 2, "nombre": "El Faro", "barrio": "El Pópulo",
     "especialidad": "choco frito", "precio": 30},
    {"id": 3, "nombre": "Bar Cañailla", "barrio": "La Viña",
     "especialidad": "cañailla", "precio": 22},
]

# Create your views here.
def portada(request):
    #import ipdb; ipdb.set_trace()
    return HttpResponse(
        "<h1>De tapeo por Cádiz</h1>"
        "<p>Guía de bares del casco antiguo. En obras</p>"
    )

def listado(request):
    contexto = {"bares": BARES}
    return render(request, "bares/listado.html", contexto)

def inspector(request):
    return HttpResponse(
        f"method: {request.method}\n"
        f"path: {request.path}\n"
        f"GET: {request.GET}\n",
        content_type="text/plain; charset= utf-8"
        )
def buscar(request):
    termino = request.GET.get("q", "").strip()
    if termino == "":
        return HttpResponse("Escribe un término de búsqueda: /bares/buscar/?q=camarones")
    return HttpResponse(f"Buscando...{escape(termino)}")

def detalle (request,pk):
    for bar in BARES:
        if bar["id"] == pk:
            return render(request, "bares/detalle.html", {"bar" : bar})
    return HttpResponseNotFound("No hay ningún bar con ese identificador.")
