from django.db import models
from django.contrib.auth.models import User


class Categorie(models.Model):
    nom = models.CharField(max_length=100)

    def __str__(self):
        return self.nom

    class Meta:
        verbose_name = "Catégorie"
        verbose_name_plural = "Catégories"


class Livre(models.Model):
    titre = models.CharField(max_length=200)
    auteur = models.CharField(max_length=150)
    isbn = models.CharField(max_length=20, unique=True)
    categorie = models.ForeignKey(Categorie, on_delete=models.SET_NULL, null=True, blank=True)
    description = models.TextField(blank=True)
    disponible = models.BooleanField(default=True)
    date_ajout = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.titre} — {self.auteur}"

    class Meta:
        verbose_name = "Livre"
        ordering = ['titre']


class Emprunt(models.Model):
    STATUT_CHOICES = [
        ('en_cours', 'En cours'),
        ('retourne', 'Retourné'),
        ('en_retard', 'En retard'),
    ]

    lecteur = models.ForeignKey(User, on_delete=models.CASCADE, related_name='emprunts')
    livre = models.ForeignKey(Livre, on_delete=models.CASCADE, related_name='emprunts')
    date_emprunt = models.DateField(auto_now_add=True)
    date_retour_prevue = models.DateField()
    date_retour_effective = models.DateField(null=True, blank=True)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='en_cours')

    def __str__(self):
        return f"{self.lecteur.username} → {self.livre.titre}"

    class Meta:
        verbose_name = "Emprunt"
        ordering = ['-date_emprunt']
