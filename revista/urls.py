from django.urls import path
from .views import (
    CustomLoginView, custom_logout, home, lista_articulos, detalle_articulo,
    lista_autorizadores, acerca,
    crear_articulo, revisar_articulos
)

urlpatterns = [
    path('', home, name='home'),
    path('articulos/', lista_articulos, name='lista_articulos'),
    path('articulos/<int:articulo_id>/', detalle_articulo, name='detalle_articulo'),
    path('articulos/crear/', crear_articulo, name='crear_articulo'),
    path('articulos/revisar/', revisar_articulos, name='revisar_articulos'),
    path('autorizadores/', lista_autorizadores, name='autorizadores'),
    path('acerca/', acerca, name='acerca'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', custom_logout, name='logout'),
]