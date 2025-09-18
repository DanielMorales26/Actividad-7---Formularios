from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import logout
from django.contrib.auth.views import LoginView
from django.urls import reverse_lazy
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Articulo, EstudianteAutorizador

# ---------- LOGIN / LOGOUT ----------
class CustomLoginView(LoginView):
    template_name = 'revista/login.html'
    redirect_authenticated_user = True

    def get_success_url(self):
        return reverse_lazy('home')

def custom_logout(request):
    logout(request)
    return redirect('home')

# ---------- PÁGINA PRINCIPAL ----------
def home(request):
    articulos = Articulo.objects.filter(autorizado=True).order_by('-fecha_publicacion')[:5]
    es_autorizador = False
    if request.user.is_authenticated:
        es_autorizador = EstudianteAutorizador.objects.filter(usuario=request.user).exists()
    return render(request, 'revista/home.html', {'articulos': articulos, 'es_autorizador': es_autorizador})

# ---------- ARTÍCULOS ----------
def lista_articulos(request):
    articulos = Articulo.objects.filter(autorizado=True).order_by('-fecha_publicacion')
    return render(request, 'revista/articulos.html', {'articulos': articulos})

def detalle_articulo(request, articulo_id):
    articulo = get_object_or_404(Articulo, id=articulo_id)
    return render(request, 'revista/detalle_articulo.html', {'articulo': articulo})

def crear_articulo(request):
    if request.method == 'POST':
        titulo = request.POST.get('titulo')
        contenido = request.POST.get('contenido')
        autor = request.user if request.user.is_authenticated else None
        if titulo and contenido:
            Articulo.objects.create(titulo=titulo, contenido=contenido, autor=autor)
            messages.success(request, "Artículo creado y pendiente de revisión.")
            return redirect('lista_articulos')
        else:
            messages.error(request, "Todos los campos son obligatorios.")
    return render(request, 'revista/crear_articulo.html')

@login_required
def revisar_articulos(request):
    if not EstudianteAutorizador.objects.filter(usuario=request.user).exists():
        messages.error(request, "No tienes permisos para revisar artículos.")
        return redirect('home')

    articulos = Articulo.objects.filter(autorizado=False)

    if request.method == 'POST':
        articulo_id = request.POST.get('articulo_id')
        accion = request.POST.get('accion')
        articulo = get_object_or_404(Articulo, id=articulo_id)
        if accion == 'aprobar':
            articulo.autorizado = True
            articulo.save()
            messages.success(request, f'Artículo "{articulo.titulo}" aprobado.')
        elif accion == 'rechazar':
            articulo.delete()
            messages.error(request, f'Artículo "{articulo.titulo}" rechazado.')
        return redirect('revisar_articulos')

    return render(request, 'revista/revisar_articulos.html', {'articulos': articulos})

# ---------- AUTORIZADORES ----------
def lista_autorizadores(request):
    autorizadores = EstudianteAutorizador.objects.all()
    return render(request, 'revista/autorizadores.html', {'autorizadores': autorizadores})

# ---------- ACERCA ----------
def acerca(request):
    return render(request, 'revista/acerca.html')