from django.db import models

# Create your models here.
class Categorie(models.Model):
    Cat_id = models.AutoField(primary_key=True)
    nom = models.CharField(max_length=100)

class Annonce(models.Model):
    status = {
        'Validé' : 'Valide',
        'Rejeter' : 'Rejeter',
        'En attente' : 'En attente',
    }
    Article_id = models.AutoField(primary_key=True)
    titre = models.CharField(max_length=100)
    descritpion = models.TextField()
    prix = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    image = models.ImageField(upload_to='images/', null=True, blank=True)
    statut = models.CharField(max_length=10, choices=status, default='En attente')
    categorie = models.ForeignKey(Categorie, on_delete=models.CASCADE)
