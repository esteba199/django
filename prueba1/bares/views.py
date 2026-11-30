from django.shortcuts import render
from django.http import HttpResponse, HttpResponseNotFound
from django.utils.html import escape

# Create your views here

BARES = [
    {"id": 1, "nombre": "Casa Felipe", "barrio": "La Viña",
     "especialidad": "tortillitas de camarones", "precio": 18, "fundado": 1950},
    {"id": 2, "nombre": "El Faro", "barrio": "El Pópulo",
     "especialidad": "choco frito", "precio": 30, "fundado": 1964},
    {"id": 3, "nombre": "Bar Cañailla", "barrio": "La Viña",
     "especialidad": "cañailla", "precio": 22, "fundado": 1985},
]


def portada(request):
    return HttpResponse(
        "<h1>De tapeo por Cádiz</h1>"
        "<p>Guía de bares del casco antiguo. En obras.</p>"
    )

def contar_por_barrio(bares):
    conteo = {}
    for bar in bares:
        barrio = bar["barrio"]
        conteo[barrio] = conteo.get(barrio, 0) + 1
    return conteo


def portada(request):
    contexto = {
        "bares": BARES,
        "conteo": contar_por_barrio(BARES),
    }
    return render(request, "bares/portada.html", contexto)

def portada(request):
    return render(request, "bares/portada.html", {"bares": BARES})


def detalle(request, pk):
    for bar in BARES:
        if bar["id"] == pk:
            return render(request, "bares/detalle.html", {"bar": bar})
    return HttpResponseNotFound("No hay ningún bar con ese identificador.")


def listado(request):
    return HttpResponse("Aquí irá el listado de bares.")

def inspector(request):
    return HttpResponse(
        f"method: {request.method}\n"
        f"path: {request.path}\n"
        f"GET: {dict(request.GET)}\n",
        content_type="text/plain; charset=utf-8"
    )

def buscar(request):
    termino = request.GET.get("q", "").strip()
    if termino == "":
        return HttpResponse("Escribe un termino de busqueda: /bares/buscar/?q=camarones")
    return HttpResponse(f"Buscando... {escape(termino)}")

def buscar(request):
    valores = request.GET.getlist("q")
    termino = valores[0].strip() if valores else ""
    if termino == "":
        return HttpResponse(
            "Escribe un término de búsqueda: /bares/buscar/?q=camarones"
        )
    aviso = ""
    if len(valores) > 1:
        aviso = "<p>El parámetro q llegó repetido; solo se atiende al primero.</p>"
    return HttpResponse(f"{aviso}<p>Buscando «{escape(termino)}»...</p>")


def detalle(request, pk):
    for bar in BARES:
        if bar["id"] == pk:
            return HttpResponse(
                f"<h1>{bar['nombre']}</h1><p>Barrio: {bar['barrio']}</p>"
            )
    return HttpResponseNotFound("No hay ningún bar con ese identificador.")