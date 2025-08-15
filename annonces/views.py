from django.shortcuts import render, redirect, get_object_or_404
from pyexpat.errors import messages
from .models import Annonce, Categorie
from .forms import AnnonceForm, CategoriesForm, StatutForm
from django.contrib.auth.decorators import login_required, user_passes_test
# Create your views here.
def is_admin(user):
    return user.is_authenticated and user.role == 'Admini'

def is_client(user):
    return user.is_authenticated and user.role == 'Client'

def is_admin_or_client(user):
    return user.is_authenticated and user.role in ['Admini', 'Client']

@login_required(login_url='/authentifications/connexion/')
@user_passes_test(is_admin_or_client, login_url='/authentifications/connexion/')
def liste_annonce(request):
    annonces = Annonce.objects.all()
    return render(request, 'liste_annonces.html', {'annonces': annonces})

@login_required(login_url='/authentifications/connexion/')
@user_passes_test(is_admin_or_client, login_url='/authentifications/connexion/')
def annonce(request):
    if request.method == "POST":
        form = AnnonceForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('liste_annonces')
    else:
        form = AnnonceForm()
    return render(request, 'PosterAnnonce.html', {'form': form})

@login_required(login_url='/authentifications/connexion/')
@user_passes_test(is_admin_or_client, login_url='/authentifications/connexion/')
def cat(request):
    if request.method == "POST":
        form = CategoriesForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('liste_annonces')
    else:
        form = CategoriesForm()
    return render(request, 'PosterCat.html', {'form': form})

@login_required(login_url='/authentifications/connexion/')
@user_passes_test(is_admin_or_client, login_url='/authentifications/connexion/')
def modifier(request, id):
    annonce = get_object_or_404(Annonce, Article_id=id)
    if request.method == "POST":
        form = AnnonceForm(request.POST, request.FILES, instance=annonce)
        if form.is_valid():
            form.save()
            return redirect('liste_annonces')
        else:
            messages.error(request, 'Le annoncee n\'existe pas')
    else:
        form = AnnonceForm(instance=annonce)
    return render(request, 'modifier.html', {'form': form})

@login_required(login_url='/authentifications/connexion/')
@user_passes_test(is_admin_or_client, login_url='/authentifications/connexion/')
def supprimer(request, id):
    annonce = get_object_or_404(Annonce, Article_id=id)
    annonce.delete()

@login_required(login_url='/authentifications/connexion/')
@user_passes_test(is_admin, login_url='/authentifications/connexion/')
def valider_rejeter(request, id):
    annonce = get_object_or_404(Annonce, Article_id=id)
    if request.method == "POST":
        form = StatutForm(request.POST, instance=annonce)
        if form.is_valid():
            form.save()
            return redirect('liste_annonces')
        else:
            messages.error(request, "Le formulaire est invalide.")
    else:
        form = StatutForm(instance=annonce)
    return render(request, 'valider_rejeter.html', {'form': form})
