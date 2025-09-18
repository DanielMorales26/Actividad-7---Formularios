from .models import EstudianteAutorizador

def autorizador_context(request):
    es_autorizador = False
    if request.user.is_authenticated:
        # Verifica si el usuario logueado existe como EstudianteAutorizador
        es_autorizador = EstudianteAutorizador.objects.filter(email=request.user.email).exists()
    return {'es_autorizador': es_autorizador}