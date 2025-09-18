from django import forms
from .models import EstudianteAutorizador, Articulo, Comentario

# Formularios de administración si los necesitas (opcional)
# class EstudianteAutorizadorForm(forms.ModelForm):
#     class Meta:
#         model = EstudianteAutorizador
#         fields = '__all__'

# Formulario para crear artículos (visible para cualquier visitante)
class ArticuloForm(forms.ModelForm):
    class Meta:
        model = Articulo
        fields = ['titulo', 'contenido', 'autor']  # solo estos campos

# Formulario para agregar comentarios
class ComentarioForm(forms.ModelForm):
    class Meta:
        model = Comentario
        fields = ['estudiante', 'texto']
