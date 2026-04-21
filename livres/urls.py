from django.urls import path
from . import views

urlpatterns = [
    # Auth
    path('inscription/', views.inscription, name='inscription'),
    path('connexion/', views.connexion, name='connexion'),
    path('deconnexion/', views.deconnexion, name='deconnexion'),

    # Public
    path('', views.accueil, name='accueil'),
    path('catalogue/', views.catalogue, name='catalogue'),
    path('livre/<int:pk>/', views.detail_livre, name='detail_livre'),

    # Lecteur
    path('livre/<int:pk>/emprunter/', views.emprunter, name='emprunter'),
    path('mes-emprunts/', views.mes_emprunts, name='mes_emprunts'),

    # Admin
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('livre/ajouter/', views.ajouter_livre, name='ajouter_livre'),
    path('livre/<int:pk>/modifier/', views.modifier_livre, name='modifier_livre'),
    path('livre/<int:pk>/supprimer/', views.supprimer_livre, name='supprimer_livre'),
    path('emprunts/', views.tous_les_emprunts, name='tous_les_emprunts'),
    path('emprunt/<int:pk>/retour/', views.retour_livre, name='retour_livre'),
]
