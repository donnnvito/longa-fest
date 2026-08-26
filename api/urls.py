# URLS de la app API
from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("vendedores", views.vendedores, name="vendedores"),
    path("vendedores/<str:rut>", views.detalles, name="vendedores_detalles")
]