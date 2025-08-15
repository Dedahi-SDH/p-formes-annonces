from django.contrib import admin
from .models import Categorie, Annonce
# Register your models here.
class AnnoncesAdmin(admin.ModelAdmin):
    list_display = ('Article_id','titre','descritpion','prix','statut', 'categorie')
    list_filter = ('Article_id','titre','descritpion','prix','statut', 'categorie')
    search_fields = ('Article_id','titre','descritpion','prix','statut', 'categorie')

class CategoriesAdmin(admin.ModelAdmin):
    list_display = ('Cat_id','nom')
    search_fields = ('Cat_id','nom')
    list_filter = ('Cat_id','nom')

admin.site.register(Categorie, CategoriesAdmin)
admin.site.register(Annonce, AnnoncesAdmin)
