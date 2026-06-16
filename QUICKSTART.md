# 🚀 NianwaSafe - Guide de Démarrage Rapide

## 5 Minutes pour Lancer le Projet

### ✅ Étape 1 : Prérequis
```bash
# Vérifier Python 3.8+
python --version

# Vérifier pip
pip --version
```

### ✅ Étape 2 : Installation
```bash
# Cloner/Accéder au projet
cd Nianwasafe_project

# Créer l'environnement virtuel
python -m venv env

# Activer l'environnement
# Sur Windows:
env\Scripts\activate
# Sur Mac/Linux:
source env/bin/activate

# Installer les dépendances
pip install -r requirements.txt
```

### ✅ Étape 3 : Démarrer Django
```bash
# Migrer la base de données
python manage.py migrate

# Créer un super utilisateur (optionnel)
python manage.py createsuperuser

# Lancer le serveur
python manage.py runserver
```

### ✅ Étape 4 : Accéder à l'Application
```
🌐 http://localhost:8000/login/
```

---

## 🎯 Premier Test

### Créer un Compte
1. Aller à http://localhost:8000/register/
2. Remplir le formulaire
3. Cliquer "Créer un Compte"

### Se Connecter
1. Aller à http://localhost:8000/login/
2. Email: votre@email.com
3. MDP: votremotdepasse
4. Cliquer "Se Connecter"

### Voir le Dashboard
1. Vous êtes maintenant sur http://localhost:8000/
2. Explorez les différentes sections

---

## 📑 Navigation Complète

| Icône | Page | URL | Description |
|-------|------|-----|-------------|
| 📊 | Dashboard | `/` | Statistiques & graphiques |
| 🔬 | Analyse | `/analyse/` | Prédiction AVC |
| 👕 | Moniteurs | `/capteurs/` | T-shirt connecté |
| 🚨 | Alertes | `/alertes/` | Gestion alertes & contacts |
| 👥 | Patients | `/patients/` | Gestion des patients |
| ⚙️ | Paramètres | `/parametres/` | Profil & préférences |

---

## 🔐 Authentification

### Pages d'Auth
- **Login** : `/login/` - Se connecter
- **Register** : `/register/` - Créer un compte
- **Forgot Password** : `/forgot-password/` - Récupérer MDP

### Fonctionnalités
✅ Validation email  
✅ Force du mot de passe  
✅ Mémorisation du login  
✅ Récupération 3 étapes  
✅ Connexion sociale (simulée)  

---

## 👥 Gestion Patients

### Ajouter un Patient
1. Aller à `/patients/`
2. Cliquer "Ajouter un Patient"
3. Remplir le formulaire
4. ⚡ L'ID unique est **auto-généré** (NS-2026-XXXXXXXXXX)

### Chercher un Patient
1. Utiliser la barre de recherche
2. Filtrer par nom, âge, spécialité

### Modifier/Supprimer
1. Cliquer les boutons d'action
2. Éditer et sauvegarder

---

## 🔬 Analyse Prédictive

### Faire une Prédiction
1. Aller à `/analyse/`
2. Remplir le formulaire :
   - Âge
   - IMC
   - Glycémie
   - Hypertension
   - Maladie cardiaque
   - Statut tabagique
3. Cliquer "Lancer l'Inférence API"

### Résultats
- Probabilité AVC (%)
- Score cardiaque
- Niveau de risque (Faible/Élevé)

---

## 👕 Moniteurs Connectés

### Affichage Temps Réel
- **Fréquence Cardiaque** (bpm)
- **Pression Artérielle** (mmHg)
- **SpO2** - Oxygène (%)
- **Température** (°C)

### Fonctionnalités
✅ Graphiques 24h  
✅ Historique temps réel  
✅ Statut T-shirt  
✅ Batterie & signal  

---

## 🚨 Système d'Alertes

### Types d'Alertes
- 🔴 **Critique** : FC très élevée, risque AVC
- 🟠 **Avertissement** : PA élevée, batterie faible
- 🔵 **Info** : Notifications système

### Contacts d'Urgence
1. Aller à `/alertes/`
2. Cliquer "Ajouter un Contact"
3. Remplir : Nom, relation, téléphone, email
4. Boutons d'action : Appeler, SMS, Modifier

---

## ⚙️ Paramètres

### Profil
- Nom complet
- Email
- Spécialité médicale
- Numéro de licence

### Sécurité
- Changer le mot de passe
- 2FA (à implémenter)
- Gestion des sessions

### Préférences
- Langue
- Thème
- Notifications
- Sauvegardes automatiques

### API
- URL de l'API FastAPI
- Test de connexion
- Status de connexion

---

## 🎨 Personalisation

### Changer les Couleurs

Éditer dans chaque template :
```css
:root {
    --primary: #4361ee;        /* Bleu */
    --danger: #f72585;         /* Rose/Rouge */
    --success: #4cc9f0;        /* Cyan */
}
```

### Changer les Polices

Chercher `font-family` et remplacer :
```css
font-family: 'Ma Police', sans-serif;
```

---

## 🔌 Intégration API FastAPI

### Configuration
1. Aller à `/parametres/`
2. Section "Intégrations"
3. Entrer l'URL : `http://localhost:8001`
4. Cliquer "Tester la connexion"

### Format de Données
```json
POST /predict_avc
{
    "age": 65,
    "bmi": 28.5,
    "avg_glucose_level": 105.0,
    "hypertension": 1,
    "heart_disease": 0,
    "smoking_status": "formerly smoked"
}
```

### Réponse
```json
{
    "probability": 0.75,
    "risk_level": "Élevé",
    "score_cardio": 0.8
}
```

---

## 📊 Données Simulées

L'application utilise des **données simulées** par défaut :
- Capteurs : mise à jour aléatoire tous les 3s
- Patients : stockés en localStorage
- Alertes : prédéfinies pour la démo
- Graphiques : données factices

Pour utiliser des **vraies données** : intégrer une BD et l'API FastAPI.

---

## 🐛 Dépannage Rapide

### L'app ne démarre pas
```bash
# Vérifier les erreurs
python manage.py check

# Vérifier les migrations
python manage.py migrate

# Réinstaller les dépendances
pip install --upgrade -r requirements.txt
```

### La page ne s'affiche pas
```bash
# Vérifier le serveur
# CTRL+C pour arrêter
# Relancer: python manage.py runserver
```

### API FastAPI non accessible
- Vérifier que FastAPI tourne sur le port 8001
- Vérifier l'URL dans `/parametres/`
- Les fonctionnalités continuent en mode démo

---

## 📱 Test Mobile

### Voir sur Mobile
1. Obtenir l'IP locale : `ipconfig getifaddr en0`
2. Accéder via : `http://192.168.x.x:8000`

### Responsive Design
L'app adapte son interface selon l'écran :
- 🖥️ Desktop : interface complète
- 📱 Tablette : colonnes réduites
- 📲 Mobile : une colonne, navigation compacte

---

## 🎬 Démo Rapide (5 min)

```
1. Créer un compte (30s)
   → /register/

2. Se connecter (20s)
   → /login/

3. Voir le dashboard (30s)
   → /

4. Faire une analyse (60s)
   → /analyse/

5. Ajouter un patient (60s)
   → /patients/ → "Ajouter"

6. Voir les alertes (60s)
   → /alertes/

7. Vérifier les capteurs (60s)
   → /capteurs/
```

**Total : ~5 minutes**

---

## 💡 Astuces

### Mémoriser le Login
✅ Cocher "Se souvenir de moi" sur `/login/`

### Chercher un Patient
✅ Utiliser la barre de recherche sur `/patients/`

### Tester les Alertes
✅ Aller sur `/alertes/` pour voir les exemples

### Modifier l'API
✅ URL configurable dans `/parametres/` → "Intégrations"

### Exporter les Données
✅ Bouton "Exporter" dans `/parametres/`

---

## 🚀 Prochaines Étapes

Après le démarrage rapide :

1. **Intégrer une BD** (PostgreSQL recommandée)
2. **Connecter l'API FastAPI** (pour prédictions réelles)
3. **Ajouter l'authentification réelle** (Django Auth + JWT)
4. **Déployer en production** (Heroku/Docker/AWS)
5. **Ajouter les emails** (alertes temps réel)

---

## 📞 Besoin d'Aide?

Consultez :
- 📖 **README.md** - Documentation complète
- ⚙️ **CONFIG.md** - Configuration avancée
- 🔧 **Django Docs** : https://docs.djangoproject.com/

---

## ✅ Maintenant vous êtes prêt!

🎉 **Bienvenue sur NianwaSafe!**

Commencez par : http://localhost:8000/login/

---

**Bonne santé cardiaque! ❤️**
