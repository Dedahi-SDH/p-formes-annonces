from django.shortcuts import render, redirect
from .forms import AuthForm
from .models import Utilisateurs
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
# Create your views here.

#formulaire d'inscription
def Inscription(request):
    if request.method == "POST":
        form = AuthForm(request.POST)
        if form.is_valid():
            user = form.save()
            role = form.cleaned_data['role']
            return redirect('connexion')
    else:
        form = AuthForm()
    return render(request, 'inscription.html', {'form': form})

#formulaire de connexion:
def connexion(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            next_url = request.GET.get('next', 'liste_annonces')
            return redirect(next_url)
        else:
            messages.error(request, "Nom d'utilisateur ou mot de passe incorrect !")

    return render(request, 'connexion.html')

#formulaire de deconnexion:
def deconnexion(request):
    logout(request)
    return redirect('connexion')





