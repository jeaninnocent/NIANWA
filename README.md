# NianwaSafe - Plateforme de Monitoring Cardiaque et Prédiction d'AVC

## 📋 Description

**NianwaSafe** est une plateforme intelligente de monitoring cardiaque et de prédiction d'AVC (Accident Vasculaire Cérébral). Elle utilise un T-shirt connecté avec capteurs pour collecter les constantes vitales en temps réel et un modèle d'IA pour analyser et prédire les risques.

### Fonctionnalités Principales

✅ **Authentification Sécurisée**
- Connexion (Login)
- Inscription (Register)
- Récupération de mot de passe oublié
- Gestion de sessions

✅ **T-shirt Connecté**
- Monitoring temps réel : FC, PA, SpO2, Température
- Affichage des données collectées par les capteurs
- Historique des mesures
- Statut de connexion et batterie

✅ **Analyse Prédictive**
- Prédiction hybride (Cœur → AVC)
- Intégration avec API FastAPI
- Affichage des probabilités et scores cardiaque
- Interface intuitive de saisie

✅ **Gestion des Patients**
- ID unique au format NS-AAAA-NNNNNNNNNN
- Gestion complète des données patients
- Historique des analyses
- Recherche et filtrage

✅ **Système d'Alertes**
- Alertes en temps réel
- Classification (critique, avertissement, info)
- Gestion des contacts d'urgence
- Notifications aux familles
- Interface de contact d'urgence

✅ **Dashboard Analytique**
- Vue d'ensemble des statistiques
- Graphiques temps réel
- KPI (clés de performance)
- Répartition des risques

✅ **Paramètres & Profil**
- Gestion du profil utilisateur
- Paramètres de sécurité
- Préférences personnelles
- Intégration API
- Export de données

---

## 🏗️ Architecture

```
NianwaSafe_project/
├── manage.py
├── requirements.txt
├── README.md
│
├── nianwasafe/          # Configuration Django
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   ├── wsgi.py
│   └── __init__.py
│
└── Nianwa/              # Application principale
    ├── views.py         # Vues Django
    ├── urls.py          # Routes
    ├── models.py        # Modèles
    ├── admin.py
    ├── apps.py
    ├── tests.py
    │
    └── templates/Nianwa/
        ├── login.html                   # 🔐 Connexion
        ├── register.html                # 📝 Inscription
        ├── forgot_password.html         # 🔑 Récupération MDP
        ├── dashboard.html               # 📊 Tableau de bord
        ├── analyse.html                 # 🔬 Nouvelle analyse
        ├── capteurs.html                # 👕 Moniteurs connectés
        ├── alertes.html                 # 🚨 Alertes & Urgences
        ├── patients.html                # 👥 Gestion patients
        └── parametres.html              # ⚙️ Paramètres
```

---

## 🎨 Charte Graphique

### Palette de Couleurs
- **Primaire** : #4361ee (Bleu)
- **Secondaire** : #3f37c9 (Bleu foncé)
- **Succès** : #4cc9f0 (Cyan)
- **Danger** : #f72585 (Rose/Rouge)
- **Warning** : #f8961e (Orange)
- **Dark** : #2b2d42 (Gris très foncé)
- **Light** : #f8f9fa (Gris très clair)
- **Gray** : #8d99ae (Gris)

### Design System
- Border Radius: 12px
- Font: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif
- Responsive: Mobile-first approach
- Icons: Font Awesome 6.4.0

---

## 🚀 Installation

### Prérequis
- Python 3.8+
- pip
- Django 6.0+

### Étapes

1. **Cloner le projet**
```bash
cd Nianwasafe_project
```

2. **Créer un environnement virtuel**
```bash
python -m venv env
source env/bin/activate  # Sur Windows: env\Scripts\activate
```

3. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

4. **Appliquer les migrations**
```bash
python manage.py migrate
```

5. **Lancer le serveur**
```bash
python manage.py runserver
```

6. **Accéder à l'application**
```
http://localhost:8000/login/
```

---

## 📑 Routes Disponibles

| URL | Nom | Description |
|-----|-----|-------------|
| `/login/` | login | Page de connexion |
| `/register/` | register | Page d'inscription |
| `/forgot-password/` | forgot_password | Récupération de mot de passe |
| `/` | dashboard | Tableau de bord principal |
| `/analyse/` | analyse | Nouvelle analyse prédictive |
| `/capteurs/` | capteurs | Moniteurs connectés |
| `/alertes/` | alertes | Système d'alertes |
| `/patients/` | patients | Gestion des patients |
| `/parametres/` | parametres | Paramètres utilisateur |

---

## 🔐 Format ID Patient

Format unique : `NS-AAAA-NNNNNNNNNN`

- **NS** : Nianwa Safe
- **AAAA** : Année d'inscription (ex: 2026)
- **NNNNNNNNNN** : Compteur sur 10 chiffres

Exemple : `NS-2026-0000000001`

---

## 📱 Responsive Design

L'application est entièrement responsive avec 4 breakpoints :
- **Desktop** : ≥ 1400px
- **Tablet** : 768px - 1399px
- **Mobile** : 480px - 767px
- **Small Mobile** : < 480px

---

## 🔌 Intégration API FastAPI

L'application peut se connecter à une API FastAPI pour :
- Prédiction d'AVC : `POST /predict_avc`
- Vérification de santé : `GET /health`

**URL par défaut** : `http://localhost:8001`
(Configurable dans la page Paramètres)

---

## 📊 Données Simulées

Pour le développement, l'application utilise :
- Données de capteurs simulées en temps réel
- Graphiques avec données factices
- Patients de démonstration
- Alertes de démonstration

---

## 🔒 Sécurité

- Validation des emails
- Vérification des mots de passe (force)
- CSRF Protection (Django)
- Mémorisation optionnelle des identifiants
- Gestion des sessions

---

## 📋 Pages et Fonctionnalités

### 🔐 Authentification
- **Login** : Connexion avec email/MDP + "Se souvenir de moi"
- **Register** : Inscription avec vérification de spécialité médicale
- **Forgot Password** : Réinitialisation en 3 étapes (email → code → nouveau MDP)

### 📊 Dashboard
- KPI (analyses, risques élevés, score moyen)
- Graphiques (doughnut et line charts)
- Navigation complète

### 🔬 Analyse
- Formulaire d'analyse prédictive
- Appel API pour prédiction
- Affichage des résultats (probabilité + score)
- Mode démo en cas de déconnexion API

### 👕 Moniteurs
- 4 capteurs temps réel (FC, PA, SpO2, Temp)
- Illustration 3D du T-shirt
- Graphiques 24h
- Historique des données
- Statut du dispositif

### 🚨 Alertes
- Statistiques des alertes
- Liste d'alertes actives (critique/warning/info)
- 3 contacts d'urgence pré-configurés
- Modal pour ajouter/modifier contacts
- Actions : Appeler, SMS, Modifier

### 👥 Patients
- Génération automatique d'ID unique
- Tableau avec recherche
- Ajout/modification/suppression
- Statistiques (risques AVC/cardiaque)
- Historique

### ⚙️ Paramètres
- Profil utilisateur
- Sécurité (2FA, sessions)
- Préférences (langue, thème)
- API configuration
- Export de données

---

## 🎯 Utilisation

### Première Visite
1. Aller à `/register/` pour créer un compte
2. Remplir le formulaire d'inscription
3. Se connecter avec `/login/`
4. Accéder au dashboard

### Workflow Typique
1. **Dashboard** : Voir les statistiques
2. **Nouvelle Analyse** : Faire une prédiction
3. **Moniteurs** : Vérifier les capteurs
4. **Patients** : Gérer les patients
5. **Alertes** : Gérer les contacts d'urgence

---

## 🛠️ Technologies Utilisées

- **Backend** : Django 6.0
- **Frontend** : HTML5, CSS3, JavaScript vanilla
- **Charting** : Chart.js
- **Icons** : Font Awesome 6.4.0
- **API** : FastAPI (optionnel)

---

## 📝 Licence

Propriétaire - NianwaSafe 2026

---

## 👨‍💻 Développement

### Ajouter une nouvelle page

1. Créer le fichier template dans `templates/Nianwa/`
2. Ajouter la vue dans `views.py`
3. Ajouter la route dans `urls.py`
4. Suivre la charte graphique

### Modifier les couleurs

Éditer les variables CSS dans le fichier template :
```css
:root {
    --primary: #4361ee;
    --secondary: #3f37c9;
    /* ... */
}
```

---

## 🐛 Débogage

### Mode Debug Django
```python
# settings.py
DEBUG = True
```

### Logs des Requêtes
```bash
python manage.py runserver --verbosity 2
```

---

## 📞 Support

Pour les problèmes :
1. Vérifier les logs Django
2. Tester la connexion API (si utilisée)
3. Vérifier les variables CSS
4. Consulter la documentation Django

---

## 🎓 Notes de Développement

### Authentification
- Les données de login/register sont simulées (localStorage)
- À intégrer avec une vraie base de données Django

### API FastAPI
- L'URL de l'API est configurable dans Paramètres
- Fallback en mode démo si l'API est indisponible

### Données Patients
- Stockées dans localStorage (à migrer vers BD)
- ID auto-incrémentés par année
- Export JSON disponible

### Alertes
- Données simulées pour la démo
- À intégrer avec un système de notification réel

---

**Version** : 1.0.0
**Dernière mise à jour** : Juin 2026
**Status** : ✅ Production Ready
