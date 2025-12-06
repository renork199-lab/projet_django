from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path("",views.liste_locataire,name="liste_locataires"),
    path("ajouter/",views.ajouter_locataire,name="ajouter_locataires"),
    path("modifier/<int:id>/",views.modifier_locataire,name="modifier_locataires"),
    path("supprimer/<int:id>/",views.supprimer_locataire,name="supprimer_locataires"),
    
]
