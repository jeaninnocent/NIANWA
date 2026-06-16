from django.urls import path
from . import views

urlpatterns = [
    # ----- Application -----
    path('', views.dashboard, name='dashboard'),
    path('analyse/', views.analyse, name='analyse'),
    path('capteurs/', views.capteurs, name='capteurs'),
    path('alertes/', views.alertes, name='alertes'),
    path('patients/', views.patients, name='patients'),
    path('parametres/', views.parametres, name='parametres'),

    # ----- Authentification -----
    path('auth/inscription/', views.register_view, name='register'),
    path('auth/connexion/', views.login_view, name='login'),
    path('auth/verification-2fa/', views.verify_2fa_view, name='verify_2fa'),
    path('auth/renvoyer-otp/', views.resend_otp_view, name='resend_otp'),
    path('auth/deconnexion/', views.logout_view, name='logout'),
    path('auth/mot-de-passe-oublie/', views.forgot_password_view, name='forgot_password'),
    path('auth/reset-password/<str:token>/', views.reset_password_view, name='reset_password'),

    # ----- Profil -----
    path('profil/avatar/', views.upload_avatar, name='upload_avatar'),
]
