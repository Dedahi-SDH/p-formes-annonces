from django.urls import path
from . import views

urlpatterns = [
    path('lites_annonces/', views.liste_annonce, name="liste_annonces"),
    path('Poster/', views.annonce, name="Poste"),
    path('PosterCat/', views.cat, name="PosterCat"),
    path('modifier/<int:id>/', views.modifier, name="modifier"),
    path('supprimer/<int:id>/', views.modifier, name="supprimer"),
    path('valider_rejeter/<int:id>/', views.valider_rejeter, name="valider_rejeter"),
]