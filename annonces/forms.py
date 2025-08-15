from django import forms
from .models import Categorie, Annonce

class AnnonceForm(forms.ModelForm):
    class Meta:
        exclude = ['statut']
        model = Annonce
        fields = [
            'titre', 'descritpion', 'prix', 'image', 'categorie'
        ]
        labels = {
            'titre': "Le titre d'anonnce",
            'descritpion': "La description d'anonnce",
            'prix': "Le prix d'anonnce",
            'image': "Le image d'anonnce",
            'categorie': "Le categorie"
        }
        widgets = {
            'titre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Titre',
            }),
            'description': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Description',
            }),
            'prix': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Prix',
            }),
            'image': forms.FileInput(attrs={
                'class': 'form-control',
                'placeholder': 'Image',
            }),
        }

        error_messages = {
            'titre': {
                'required': "Titre invalide",
            },
            'descritpion': {
                'required': "La descritpion ne doit pas contenir le titre d'anonnce",
            },
            'prix': {
                'required': "Le prix est invalide",
            },
            'image': {
                'required': "Problem dans l'image",
            },

        }

class CategoriesForm(forms.ModelForm):
    class Meta:
        model = Categorie
        fields = ['nom']
        labels = {'nom': "nom du categorie"}

class StatutForm(forms.ModelForm):
    class Meta:
        model = Annonce
        fields = ['statut']