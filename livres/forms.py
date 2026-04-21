from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Livre, Emprunt, Categorie


class InscriptionForm(UserCreationForm):
    email = forms.EmailField(required=True, label="Adresse email")
    first_name = forms.CharField(max_length=50, required=True, label="Prénom")
    last_name = forms.CharField(max_length=50, required=True, label="Nom")

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2']


class LivreForm(forms.ModelForm):
    class Meta:
        model = Livre
        fields = ['titre', 'auteur', 'isbn', 'categorie', 'description', 'disponible']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
        }


class EmpruntForm(forms.ModelForm):
    class Meta:
        model = Emprunt
        fields = ['date_retour_prevue']
        widgets = {
            'date_retour_prevue': forms.DateInput(attrs={'type': 'date'}),
        }
        labels = {
            'date_retour_prevue': 'Date de retour prévue',
        }


class RetourForm(forms.ModelForm):
    class Meta:
        model = Emprunt
        fields = ['date_retour_effective']
        widgets = {
            'date_retour_effective': forms.DateInput(attrs={'type': 'date'}),
        }
        labels = {
            'date_retour_effective': 'Date de retour effective',
        }
