from django.db import models
from django.contrib.auth.models import AbstractUser
# # Create your models here.
class Utilisateurs(AbstractUser):
    choix_role = [
        ('Admini', 'Administrateur'),
        ('Client', 'client'),
    ]
    role = models.CharField(max_length=50, choices=choix_role, default='Client')
    telephone = models.CharField(max_length=11, unique=True)
