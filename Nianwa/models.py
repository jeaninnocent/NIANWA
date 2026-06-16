import random
import string
from datetime import timedelta

from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.db import models
from django.utils import timezone


# ---------------------------------------------------------------------------
# Manager personnalisé pour le modèle User
# ---------------------------------------------------------------------------

class UserManager(BaseUserManager):
    """Manager pour le modèle User personnalisé."""

    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("L'adresse e-mail est obligatoire.")
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        return self.create_user(email, password, **extra_fields)


# ---------------------------------------------------------------------------
# Modèle User personnalisé  (email comme identifiant principal)
# ---------------------------------------------------------------------------

class User(AbstractBaseUser, PermissionsMixin):
    """Utilisateur NianwaSafe (médecin / personnel de santé)."""

    first_name  = models.CharField("Prénom", max_length=60)
    last_name   = models.CharField("Nom", max_length=60)
    email       = models.EmailField("Adresse e-mail", unique=True)
    phone       = models.CharField("Numéro de téléphone", max_length=20, blank=True)

    # Flags Django requis
    is_active   = models.BooleanField("Actif", default=True)
    is_staff    = models.BooleanField("Staff", default=False)

    # 2FA activé ou non
    is_2fa_enabled = models.BooleanField("2FA activé", default=True)

    # Photo de profil
    avatar = models.ImageField(
        "Photo de profil",
        upload_to='avatars/',
        blank=True,
        null=True,
    )

    # Méta
    date_joined = models.DateTimeField("Date d'inscription", default=timezone.now)

    objects = UserManager()

    USERNAME_FIELD  = 'email'
    REQUIRED_FIELDS = ['first_name', 'last_name']

    class Meta:
        verbose_name        = "Utilisateur"
        verbose_name_plural = "Utilisateurs"

    def __str__(self):
        return f"{self.first_name} {self.last_name} <{self.email}>"

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}".strip()


# ---------------------------------------------------------------------------
# Modèle OTP  (code 6 chiffres, validité 10 minutes)
# ---------------------------------------------------------------------------

def _otp_expiry():
    return timezone.now() + timedelta(minutes=10)


def _generate_otp():
    return ''.join(random.choices(string.digits, k=6))


class OTPToken(models.Model):
    """Code OTP à usage unique pour la 2FA."""

    user       = models.ForeignKey(User, on_delete=models.CASCADE, related_name='otp_tokens')
    code       = models.CharField("Code OTP", max_length=6, default=_generate_otp)
    created_at = models.DateTimeField("Créé le", default=timezone.now)
    expires_at = models.DateTimeField("Expire le", default=_otp_expiry)
    is_used    = models.BooleanField("Utilisé", default=False)

    class Meta:
        verbose_name        = "Token OTP"
        verbose_name_plural = "Tokens OTP"
        ordering            = ['-created_at']

    def __str__(self):
        return f"OTP {self.code} pour {self.user.email}"

    @property
    def is_valid(self):
        """Retourne True si le code est encore valide (non expiré et non utilisé)."""
        return not self.is_used and timezone.now() <= self.expires_at

    def consume(self):
        """Marque le token comme utilisé."""
        self.is_used = True
        self.save(update_fields=['is_used'])


# ---------------------------------------------------------------------------
# Modèle PasswordResetToken
# ---------------------------------------------------------------------------

def _reset_expiry():
    return timezone.now() + timedelta(hours=1)


class PasswordResetToken(models.Model):
    """Token sécurisé pour la réinitialisation de mot de passe."""

    user       = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reset_tokens')
    token      = models.CharField("Token", max_length=64, unique=True)
    created_at = models.DateTimeField("Créé le", default=timezone.now)
    expires_at = models.DateTimeField("Expire le", default=_reset_expiry)
    is_used    = models.BooleanField("Utilisé", default=False)

    class Meta:
        verbose_name        = "Token de réinitialisation"
        verbose_name_plural = "Tokens de réinitialisation"

    def __str__(self):
        return f"ResetToken pour {self.user.email}"

    @property
    def is_valid(self):
        return not self.is_used and timezone.now() <= self.expires_at
