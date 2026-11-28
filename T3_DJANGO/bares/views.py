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
    #return HttpResponse("Esto es una prueba de 'content_type' en texto plano (no interpreta etiquetas y tiene otro formato de letra) en UTF-8 (por eso se ven las tildes): <b> Álvaro </b> ", content_type="text/plain; charset=utf-8",)
    contexto = {"bares": BARES}
    return render(request, "bares/listado.html", contexto)

def inspector(request):
    return HttpResponse(
        f"method: {request.method}\n"
        f"path: {request.path}\n"
        f"GET: {request.GET}\n"
        f"IP: {request.META["REMOTE_ADDR"]}\n"
        f"navegador: {request.headers.get("User-Agent", "desconocido")}\n",
        content_type="text/plain; charset=utf-8"
        )
def buscar(request):
    termino = request.GET.get("q", "").strip().casefold()
    if termino == "":
        return HttpResponse("Escribe un término de búsqueda: /bares/buscar/?q=camarones")
    return HttpResponse(f"Buscando...{escape(termino)}")

def detalle (request,pk):
    for bar in BARES:
        if bar["id"] == pk:
            return render(request, "bares/detalle.html", {"bar" : bar})
    return HttpResponseNotFound("No hay ningún bar con ese identificador.")

def acerca(request):
    return HttpResponse(
        "<p> Esto es una guía creada por Alvaro Aliaño con el framework Django </p>"
    )

def plato(request, pk):
    for bar in BARES:
        if bar["id"] == pk:
            return HttpResponse (f"{bar["especialidad"]} del {bar["nombre"]} {bar["id"]}")
    return HttpResponseNotFound(f"No se ha podido encontrar el plato porque no hay ningún bar con ese identificador: {escape(pk)}.")

#PREGUNTAS:
# ¿cuántos argumentos captura esa ruta y cuáles?
# Captura pk que es el entero que metemos en la URL para coger el bar mediante su ID 
# ¿Qué aporta a la vista el segmento fijo plato/: dato, o solo dirección? Esa diferencia entre segmento capturado y segmento fijo es la que importa.
# Una direccion