# Configuration NianwaSafe

## 📋 Guide de Configuration

### Variables d'Environnement

Créer un fichier `.env` à la racine du projet :

```env
# Django
DEBUG=True
SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=localhost,127.0.0.1

# Base de données
DB_ENGINE=django.db.backends.sqlite3
DB_NAME=db.sqlite3

# API FastAPI
API_URL=http://localhost:8001
API_TIMEOUT=30

# Email (pour les alertes)
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-password
```

---

## 🎨 Personnalisation Visuelle

### Modifier la Palette de Couleurs

Éditer dans chaque template (section `<style>`) :

```css
:root {
    --primary: #4361ee;           /* Couleur principale */
    --secondary: #3f37c9;         /* Couleur secondaire */
    --success: #4cc9f0;           /* Succès */
    --danger: #f72585;            /* Danger/Alerte */
    --warning: #f8961e;           /* Avertissement */
    --dark: #2b2d42;              /* Texte foncé */
    --light: #f8f9fa;             /* Arrière-plan clair */
    --gray: #8d99ae;              /* Texte gris */
}
```

### Modifier le Logo

Remplacer l'icône Font Awesome :
```html
<i class="fa-solid fa-heart-pulse"></i>
```

par votre propre logo ou autre icône.

### Changer les Polices

```css
* {
    font-family: 'Votre Police', sans-serif;
}
```

---

## 🔌 Configuration API FastAPI

### URL de l'API

Par défaut : `http://localhost:8001`

Pour changer, aller à `/parametres/` → "Intégrations" → "URL de l'API"

### Endpoints Requis

**1. Prédiction AVC**
```
POST /predict_avc
Content-Type: application/json

{
    "age": 65,
    "bmi": 28.5,
    "avg_glucose_level": 105.0,
    "hypertension": 1,
    "heart_disease": 0,
    "smoking_status": "formerly smoked"
}

Response:
{
    "probability": 0.75,
    "risk_level": "Élevé",
    "score_cardio": 0.8
}
```

**2. Vérification Santé (optionnel)**
```
GET /health

Response:
{
    "status": "ok"
}
```

---

## 🔐 Sécurité

### Django Settings

`settings.py` - Minimum recommandé :

```python
# Security
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_HSTS_SECONDS = 31536000
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True

# Database
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'nianwasafe_db',
        'USER': 'postgres',
        'PASSWORD': 'your-password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}

# Authentication
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]
```

### Mot de Passe Fort

Minimum requis :
- 8 caractères
- Minuscules + Majuscules
- Chiffres
- Caractères spéciaux

---

## 📊 Base de Données

### Structure des Patients

```python
# models.py - À implémenter

class Patient(models.Model):
    id_unique = CharField(unique=True)  # NS-AAAA-NNNNNNNNNN
    fullname = CharField(max_length=255)
    age = IntegerField()
    gender = CharField(choices=[('M', 'Male'), ('F', 'Female')])
    weight = FloatField()
    height = FloatField()
    bmi = FloatField()
    hypertension = BooleanField()
    heart_disease = BooleanField()
    avg_glucose_level = FloatField()
    smoking_status = CharField()
    stroke_risk = FloatField(default=0)
    cardio_risk = FloatField(default=0)
    date_added = DateField()
    created_at = DateTimeField(auto_now_add=True)
    updated_at = DateTimeField(auto_now=True)
```

### Structure des Utilisateurs (Médecins)

```python
class Doctor(models.Model):
    user = OneToOneField(User, on_delete=CASCADE)
    specialty = CharField()
    license_number = CharField(unique=True)
    hospital = CharField()
    phone = CharField()
    profile_image = ImageField()
    created_at = DateTimeField(auto_now_add=True)
```

### Structure des Alertes

```python
class Alert(models.Model):
    LEVEL_CHOICES = [
        ('critical', 'Critique'),
        ('warning', 'Avertissement'),
        ('info', 'Information'),
    ]
    
    patient = ForeignKey(Patient, on_delete=CASCADE)
    level = CharField(choices=LEVEL_CHOICES)
    message = TextField()
    timestamp = DateTimeField(auto_now_add=True)
    is_resolved = BooleanField(default=False)
```

---

## 🚀 Déploiement

### Heroku

```bash
# Créer Procfile
web: gunicorn nianwasafe.wsgi

# Créer requirements.txt
pip freeze > requirements.txt

# Deploy
heroku create nianwasafe
git push heroku main
heroku run python manage.py migrate
```

### Docker

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

CMD ["gunicorn", "nianwasafe.wsgi", "--bind", "0.0.0.0:8000"]
```

```bash
docker build -t nianwasafe .
docker run -p 8000:8000 nianwasafe
```

---

## 📈 Performance

### Optimisations Recommandées

1. **Caching**
```python
# Cache les graphiques
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.redis.RedisCache',
        'LOCATION': 'redis://127.0.0.1:6379/1',
    }
}
```

2. **Compression**
```python
# settings.py
MIDDLEWARE = [
    'django.middleware.gzip.GZipMiddleware',
]
```

3. **CDN**
- Utiliser un CDN pour Font Awesome
- Servir les assets statiques via CDN

---

## 🔄 Intégration Données

### Import Patients CSV

Script Python :

```python
import csv
from Nianwa.models import Patient

def import_patients(csv_file):
    with open(csv_file) as f:
        reader = csv.DictReader(f)
        for row in reader:
            Patient.objects.create(
                fullname=row['fullname'],
                age=int(row['age']),
                gender=row['gender'],
                # ... autres champs
            )
```

### Export Patients JSON

```python
from django.core import serializers

def export_patients():
    data = serializers.serialize('json', Patient.objects.all())
    with open('patients_backup.json', 'w') as f:
        f.write(data)
```

---

## 📊 Monitoring & Logs

### Logging Django

```python
# settings.py
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'file': {
            'level': 'ERROR',
            'class': 'logging.FileHandler',
            'filename': '/var/log/nianwasafe/error.log',
        },
    },
    'loggers': {
        'django': {
            'handlers': ['file'],
            'level': 'ERROR',
            'propagate': True,
        },
    },
}
```

### Monitoring des Alertes

```python
# Envoyer une alerte à un contact
from django.core.mail import send_mail

def send_emergency_alert(patient, emergency_contact):
    message = f"ALERTE: {patient.fullname} a un risque AVC élevé!"
    send_mail(
        'NianwaSafe - Alerte Urgence',
        message,
        'noreply@nianwasafe.com',
        [emergency_contact.email],
    )
```

---

## ✅ Checklist Déploiement

- [ ] DEBUG = False
- [ ] SECRET_KEY configurée
- [ ] ALLOWED_HOSTS définie
- [ ] Base de données configurée
- [ ] Variables d'environnement définies
- [ ] SSL/HTTPS activé
- [ ] Sauvegardes de BD automatisées
- [ ] Logging configuré
- [ ] Monitoring en place
- [ ] API FastAPI accessible
- [ ] Tests en production exécutés
- [ ] Documentation mise à jour

---

## 🆘 Troubleshooting

### API FastAPI Non Accessible

```python
# test_api.py
import requests

try:
    response = requests.get('http://localhost:8001/health', timeout=5)
    print(f"API Status: {response.status_code}")
except Exception as e:
    print(f"API Error: {e}")
```

### Erreurs de Permissions

```bash
# Vérifier les permissions
ls -la /path/to/nianwasafe

# Corriger les permissions
chmod 755 /path/to/nianwasafe
```

### Problèmes de Base de Données

```bash
# Vérifier les migrations
python manage.py showmigrations

# Réappliquer les migrations
python manage.py migrate --fake-initial
```

---

## 📞 Support & Ressources

- **Django Documentation** : https://docs.djangoproject.com/
- **FastAPI Documentation** : https://fastapi.tiangolo.com/
- **Bootstrap Icons** : https://fontawesome.com/
- **Chart.js** : https://www.chartjs.org/

---

**Version Configuration** : 1.0.0
**Dernière mise à jour** : Juin 2026
