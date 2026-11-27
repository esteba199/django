from django.urls import path

from bares import views

urlpatterns = [
    path("", views.portada, name="portada"),
    path("bares/", views.listado, name="listado"),
    path("bares/buscar/", views.buscar, name="buscar"),
    path("inspector/", views.inspector, name="inspector"),
    path("bares/<int:pk>/", views.detalle, name="detalle"),
    
]