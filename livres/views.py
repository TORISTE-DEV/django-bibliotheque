from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from django.utils import timezone
from .models import Livre, Emprunt, Categorie
from .forms import InscriptionForm, LivreForm, EmpruntForm, RetourForm


def is_admin(user):
    return user.is_staff




def inscription(request):
    if request.method == 'POST':
        form = InscriptionForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Compte créé avec succès !")
            return redirect('accueil')
    else:
        form = InscriptionForm()
    return render(request, 'livres/inscription.html', {'form': form})


def connexion(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Bienvenue, {user.first_name or user.username} !")
            if user.is_staff:
                return redirect('admin_dashboard')
            return redirect('accueil')
    else:
        form = AuthenticationForm()
    return render(request, 'livres/connexion.html', {'form': form})


def deconnexion(request):
    logout(request)
    messages.info(request, "Vous êtes déconnecté.")
    return redirect('connexion')




def accueil(request):
    livres = Livre.objects.all().order_by('-date_ajout')[:8]
    categories = Categorie.objects.all()
    return render(request, 'livres/accueil.html', {'livres': livres, 'categories': categories})


def catalogue(request):
    livres = Livre.objects.all()
    categorie_id = request.GET.get('categorie')
    recherche = request.GET.get('q', '')
    categories = Categorie.objects.all()

    if categorie_id:
        livres = livres.filter(categorie_id=categorie_id)
    if recherche:
        livres = livres.filter(titre__icontains=recherche) | livres.filter(auteur__icontains=recherche)

    return render(request, 'livres/catalogue.html', {
        'livres': livres,
        'categories': categories,
        'recherche': recherche,
        'categorie_id': int(categorie_id) if categorie_id else None,
    })


def detail_livre(request, pk):
    livre = get_object_or_404(Livre, pk=pk)
    return render(request, 'livres/detail_livre.html', {'livre': livre})




@login_required
def emprunter(request, pk):
    livre = get_object_or_404(Livre, pk=pk)
    if not livre.disponible:
        messages.error(request, "Ce livre n'est pas disponible.")
        return redirect('detail_livre', pk=pk)

    if request.method == 'POST':
        form = EmpruntForm(request.POST)
        if form.is_valid():
            emprunt = form.save(commit=False)
            emprunt.lecteur = request.user
            emprunt.livre = livre
            emprunt.save()
            livre.disponible = False
            livre.save()
            messages.success(request, f"Vous avez emprunté « {livre.titre} » !")
            return redirect('mes_emprunts')
    else:
        form = EmpruntForm()
    return render(request, 'livres/emprunter.html', {'livre': livre, 'form': form})


@login_required
def mes_emprunts(request):
    emprunts = Emprunt.objects.filter(lecteur=request.user).order_by('-date_emprunt')
    return render(request, 'livres/mes_emprunts.html', {'emprunts': emprunts})


 

@login_required
@user_passes_test(is_admin)
def admin_dashboard(request):
    total_livres = Livre.objects.count()
    livres_dispo = Livre.objects.filter(disponible=True).count()
    total_emprunts = Emprunt.objects.filter(statut='en_cours').count()
    emprunts_recents = Emprunt.objects.order_by('-date_emprunt')[:5]
    return render(request, 'livres/admin_dashboard.html', {
        'total_livres': total_livres,
        'livres_dispo': livres_dispo,
        'total_emprunts': total_emprunts,
        'emprunts_recents': emprunts_recents,
    })


@login_required
@user_passes_test(is_admin)
def ajouter_livre(request):
    if request.method == 'POST':
        form = LivreForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Livre ajouté avec succès !")
            return redirect('catalogue')
    else:
        form = LivreForm()
    return render(request, 'livres/livre_form.html', {'form': form, 'titre': 'Ajouter un livre'})


@login_required
@user_passes_test(is_admin)
def modifier_livre(request, pk):
    livre = get_object_or_404(Livre, pk=pk)
    if request.method == 'POST':
        form = LivreForm(request.POST, instance=livre)
        if form.is_valid():
            form.save()
            messages.success(request, "Livre modifié avec succès !")
            return redirect('catalogue')
    else:
        form = LivreForm(instance=livre)
    return render(request, 'livres/livre_form.html', {'form': form, 'titre': 'Modifier le livre'})


@login_required
@user_passes_test(is_admin)
def supprimer_livre(request, pk):
    livre = get_object_or_404(Livre, pk=pk)
    if request.method == 'POST':
        livre.delete()
        messages.success(request, "Livre supprimé.")
        return redirect('catalogue')
    return render(request, 'livres/confirmer_suppression.html', {'livre': livre})


@login_required
@user_passes_test(is_admin)
def tous_les_emprunts(request):
    emprunts = Emprunt.objects.all().order_by('-date_emprunt')
    return render(request, 'livres/tous_les_emprunts.html', {'emprunts': emprunts})


@login_required
@user_passes_test(is_admin)
def retour_livre(request, pk):
    emprunt = get_object_or_404(Emprunt, pk=pk)
    if request.method == 'POST':
        form = RetourForm(request.POST, instance=emprunt)
        if form.is_valid():
            emprunt = form.save(commit=False)
            emprunt.statut = 'retourne'
            emprunt.save()
            emprunt.livre.disponible = True
            emprunt.livre.save()
            messages.success(request, "Retour enregistré !")
            return redirect('tous_les_emprunts')
    else:
        form = RetourForm()
    return render(request, 'livres/retour_livre.html', {'emprunt': emprunt, 'form': form})
