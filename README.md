# 📚 BiblioThèque — Mini-projet Django Débutant

Projet de gestion de bibliothèque avec authentification (Admin / Lecteur), construit avec Django.

---

## 🚀 Installation rapide

```bash
# 1. Installer Django
pip install django

# 2. Appliquer les migrations
python manage.py migrate

# 3. Charger les données de démonstration (optionnel)
python manage.py shell < seed.py

# 4. Lancer le serveur
python manage.py runserver
```

Ouvrir dans le navigateur : **http://127.0.0.1:8000/**

---

## 👤 Comptes de démonstration

| Rôle    | Identifiant | Mot de passe |
|---------|-------------|--------------|
| Admin   | `admin`     | `admin123`   |
| Lecteur | `lecteur1`  | `lecteur123` |

---

## 🗂️ Structure du projet

```
bibliotheque/
├── bibliotheque/        # Configuration Django
│   ├── settings.py
│   └── urls.py
├── livres/              # Application principale
│   ├── models.py        # Livre, Catégorie, Emprunt
│   ├── views.py         # Toutes les vues
│   ├── forms.py         # Formulaires
│   ├── urls.py          # Routes
│   └── admin.py         # Interface admin Django
├── templates/livres/    # Templates HTML (Bootstrap 5)
│   ├── base.html
│   ├── accueil.html
│   ├── catalogue.html
│   ├── detail_livre.html
│   ├── emprunter.html
│   ├── mes_emprunts.html
│   ├── connexion.html
│   ├── inscription.html
│   ├── admin_dashboard.html
│   ├── tous_les_emprunts.html
│   ├── retour_livre.html
│   ├── livre_form.html
│   └── confirmer_suppression.html
└── manage.py
```

---

## ✅ Fonctionnalités

### 🔐 Authentification
- Inscription lecteur
- Connexion / Déconnexion
- Redirections selon le rôle (admin → dashboard, lecteur → accueil)

### 📖 Lecteur
- Voir le catalogue avec recherche et filtres par catégorie
- Voir les détails d'un livre
- Emprunter un livre disponible
- Suivre ses emprunts en cours

### 🛠️ Admin
- Dashboard avec statistiques
- Ajouter / Modifier / Supprimer des livres
- Voir tous les emprunts
- Enregistrer les retours de livres
- Interface admin Django native (`/admin/`)

---

## 🧱 Modèles de données

```python
Categorie : nom
Livre     : titre, auteur, isbn, categorie, description, disponible, date_ajout
Emprunt   : lecteur (FK), livre (FK), date_emprunt, date_retour_prevue,
            date_retour_effective, statut (en_cours / retourne / en_retard)
```

---

## 🎨 Stack technique
- **Backend** : Django 4/5
- **Base de données** : SQLite (développement)
- **Frontend** : Bootstrap 5 + Font Awesome 6
- **Auth** : `django.contrib.auth` + décorateurs `@login_required`, `@user_passes_test`
