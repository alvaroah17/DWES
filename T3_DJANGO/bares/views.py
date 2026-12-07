from django.shortcuts import render
from django.http import HttpResponse, HttpResponseNotFound
from django.utils.html import escape

from . import datos

BARES = [
    {"id": 1, "nombre": "Casa Felipe", "barrio": "La Viña",
     "especialidad": "tortillitas de camarones", "precio": 18, "fundado": 1952},
    {"id": 2, "nombre": "El Faro", "barrio": "El Pópulo",
     "especialidad": "choco frito", "precio": 30, "fundado": 1964},
    {"id": 3, "nombre": "Bar Cañailla", "barrio": "La Viña",
     "especialidad": "cañailla", "precio": 22, "fundado": 1987},
    {"id": 4, "nombre": 'Bar "La Esquina" & Co.', "barrio": "El Pópulo",
     "especialidad": "montaditos", "precio": 15, "fundado": 2001},
    {"id": 5, "nombre": "<b>Bar</b> Inventado", "barrio": "La Viña",
     "especialidad": "nada", "precio": 0, "fundado": 2026},
]

# Create your views here.

def portada(request):
    contexto = {"bares": datos.listar_bares()}
    return render(request, "bares/portada.html", contexto)

def listado(request):
    #return HttpResponse("Esto es una prueba de 'content_type' en texto plano (no interpreta etiquetas y tiene otro formato de letra) en UTF-8 (por eso se ven las tildes): <b> Álvaro </b> ", content_type="text/plain; charset=utf-8",)
    contexto = {"bares": datos.listar_bares()}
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
"""def buscar(request):
    termino = request.GET.get("q", "").strip().casefold()
    if termino == "":
        return HttpResponse("Escribe un término de búsqueda: /bares/buscar/?q=camarones")
    return HttpResponse(f"Buscando...{escape(termino)}")
"""
def buscar(request):
    termino = request.GET.get("q","").strip()

<<<<<<< HEAD
def detalle (request,pk):
    bares_barrio= []
    bar_encontrado = None
    for bar in BARES:
        if bar["id"] == pk:
            bar_encontrado = bar
=======
    if termino:
        resultado = datos.buscar_bares(termino)
    else:
        resultado = datos.listar_bares()
    contexto = {"resultados": resultado, "q": termino}
    return render(request, "bares/buscar.html", contexto)

def detalle(request, pk):
    bar = datos.obtener_bar(pk)
    if bar is None:
        return HttpResponseNotFound("No hay ningún bar con ese identificador.")
    return render(request, "bares/detalle.html", {"bar": bar})
>>>>>>> 65462befd04d4974c0ff30236daead4b13574bf8

    if bar_encontrado:
        for bar in BARES:
            if bar["barrio"] == bar_encontrado["barrio"] and bar["id"] != bar_encontrado["id"]:
                bares_barrio.append(bar) 
        contexto = {"bar" : bar_encontrado, "bares_barrio" : bares_barrio}    
        return render(request, "bares/detalle.html", contexto )
    else:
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

def portada(request):
    dicc_contador = {}
    for bar in BARES:
        if bar["barrio"] not in dicc_contador:
            dicc_contador[bar["barrio"]] = 1
        else:
            dicc_contador[bar["barrio"]] += 1
    contexto = {"bares": BARES, "conteo":dicc_contador}
    return render(request, "bares/portada.html", contexto)

#PREGUNTAS 04. La petición. HttpRequest y GET:
# ¿cuántos argumentos captura esa ruta y cuáles?
# Captura pk que es el entero que metemos en la URL para coger el bar mediante su ID 
# ¿Qué aporta a la vista el segmento fijo plato/: dato, o solo dirección? Esa diferencia entre segmento capturado y segmento fijo es la que importa.
# Una direccion

#PREGUNTAS 05. Plantillas y contexto
# EXPLICACION: 
# Pues antes sin |safe no confia entonces lo escapaba automaticamente por el render y 
# el navegador las muestra como texto pero no las interpreta y por eso no se le aplica 
# la etiqueta <b>negrita</b> por ejemplo
#
# Pero despues al ponerle |safe confia y el escapado se desactiva y lo interpreta
# como una etiqueta real poniendolo en negrita en vez de con las etiquetas como si fuera texto
# entonces lo peligroso seria que si fuera un <script> pues se ejecutaria tambien por inyeccion HTML

def sugerir(request):
    if request.method == "POST":
        # El cliente ha enviado el formulario: procesar.
        pass
    else:
        #Es la primera peticion a la url de surgerir
        pass