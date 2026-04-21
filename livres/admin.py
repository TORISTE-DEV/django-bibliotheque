from django.contrib import admin
from .models import Livre, Categorie, Emprunt


@admin.register(Categorie)
class CategorieAdmin(admin.ModelAdmin):
    list_display = ['nom']
    search_fields = ['nom']


@admin.register(Livre)
class LivreAdmin(admin.ModelAdmin):
    list_display = ['titre', 'auteur', 'isbn', 'categorie', 'disponible', 'date_ajout']
    list_filter = ['disponible', 'categorie']
    search_fields = ['titre', 'auteur', 'isbn']
    list_editable = ['disponible']


@admin.register(Emprunt)
class EmpruntAdmin(admin.ModelAdmin):
    list_display = ['lecteur', 'livre', 'date_emprunt', 'date_retour_prevue', 'statut']
    list_filter = ['statut']
    search_fields = ['lecteur__username', 'livre__titre']
