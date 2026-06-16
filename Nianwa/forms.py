import re

from django import forms
from django.contrib.auth import authenticate
from django.core.exceptions import ValidationError

from .models import User


# ---------------------------------------------------------------------------
# Helpers de validation
# ---------------------------------------------------------------------------

PASSWORD_PATTERN = re.compile(
    r'^(?=.*[A-Z])(?=.*[0-9])(?=.*[!@#$%^&*()_+\-=\[\]{};\':"\\|,.<>\/?]).{8,}$'
)

PHONE_PATTERN = re.compile(r'^\+?[0-9\s\-()]{7,20}$')


def validate_password_strength(value):
    if not PASSWORD_PATTERN.match(value):
        raise ValidationError(
            "Le mot de passe doit contenir au moins 8 caractères, "
            "une majuscule, un chiffre et un caractère spécial."
        )


# ---------------------------------------------------------------------------
# Formulaire d'inscription
# ---------------------------------------------------------------------------

class RegisterForm(forms.ModelForm):
    """Formulaire d'inscription complet avec validation côté serveur."""

    first_name = forms.CharField(
        label="Prénom",
        max_length=60,
        widget=forms.TextInput(attrs={
            'placeholder': 'Votre prénom',
            'autocomplete': 'given-name',
            'aria-label': 'Prénom',
        }),
        error_messages={'required': 'Le prénom est obligatoire.'},
    )

    last_name = forms.CharField(
        label="Nom",
        max_length=60,
        widget=forms.TextInput(attrs={
            'placeholder': 'Votre nom de famille',
            'autocomplete': 'family-name',
            'aria-label': 'Nom de famille',
        }),
        error_messages={'required': 'Le nom est obligatoire.'},
    )

    email = forms.EmailField(
        label="Adresse e-mail",
        widget=forms.EmailInput(attrs={
            'placeholder': 'exemple@hopital.fr',
            'autocomplete': 'email',
            'aria-label': 'Adresse e-mail',
        }),
        error_messages={
            'required': "L'adresse e-mail est obligatoire.",
            'invalid': "Veuillez saisir une adresse e-mail valide.",
        },
    )

    phone = forms.CharField(
        label="Numéro de téléphone",
        required=False,
        max_length=20,
        widget=forms.TextInput(attrs={
            'placeholder': '+221 77 000 00 00',
            'autocomplete': 'tel',
            'aria-label': 'Numéro de téléphone',
        }),
    )

    password = forms.CharField(
        label="Mot de passe",
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Créer un mot de passe sécurisé',
            'autocomplete': 'new-password',
            'aria-label': 'Mot de passe',
            'aria-describedby': 'password-strength',
        }),
        validators=[validate_password_strength],
        error_messages={'required': 'Le mot de passe est obligatoire.'},
    )

    password_confirm = forms.CharField(
        label="Confirmation du mot de passe",
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Répéter le mot de passe',
            'autocomplete': 'new-password',
            'aria-label': 'Confirmation du mot de passe',
        }),
        error_messages={'required': 'Veuillez confirmer votre mot de passe.'},
    )

    class Meta:
        model  = User
        fields = ['first_name', 'last_name', 'email', 'phone']

    def clean_email(self):
        email = self.cleaned_data.get('email', '').lower().strip()
        if User.objects.filter(email=email).exists():
            raise ValidationError("Cette adresse e-mail est déjà utilisée.")
        return email

    def clean_phone(self):
        phone = self.cleaned_data.get('phone', '').strip()
        if phone and not PHONE_PATTERN.match(phone):
            raise ValidationError("Veuillez saisir un numéro de téléphone valide.")
        return phone

    def clean(self):
        cleaned = super().clean()
        pwd  = cleaned.get('password')
        pwd2 = cleaned.get('password_confirm')
        if pwd and pwd2 and pwd != pwd2:
            self.add_error('password_confirm', "Les mots de passe ne correspondent pas.")
        return cleaned

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password'])
        if commit:
            user.save()
        return user


# ---------------------------------------------------------------------------
# Formulaire de connexion
# ---------------------------------------------------------------------------

class LoginForm(forms.Form):
    """Formulaire de connexion Email + Mot de passe."""

    email = forms.EmailField(
        label="Adresse e-mail",
        widget=forms.EmailInput(attrs={
            'placeholder': 'exemple@hopital.fr',
            'autocomplete': 'email',
            'aria-label': 'Adresse e-mail',
        }),
        error_messages={
            'required': "L'adresse e-mail est obligatoire.",
            'invalid': "Adresse e-mail invalide.",
        },
    )

    password = forms.CharField(
        label="Mot de passe",
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Votre mot de passe',
            'autocomplete': 'current-password',
            'aria-label': 'Mot de passe',
        }),
        error_messages={'required': 'Le mot de passe est obligatoire.'},
    )

    remember_me = forms.BooleanField(
        label="Se souvenir de moi",
        required=False,
        widget=forms.CheckboxInput(attrs={'aria-label': 'Se souvenir de moi'}),
    )

    def __init__(self, request=None, *args, **kwargs):
        self.request         = request
        self.user_cache      = None
        super().__init__(*args, **kwargs)

    def clean(self):
        cleaned = super().clean()
        email    = cleaned.get('email', '').lower().strip()
        password = cleaned.get('password')

        if email and password:
            self.user_cache = authenticate(
                self.request, username=email, password=password
            )
            if self.user_cache is None:
                raise ValidationError(
                    "Identifiants incorrects. Veuillez vérifier votre e-mail et mot de passe."
                )
            if not self.user_cache.is_active:
                raise ValidationError("Ce compte a été désactivé. Contactez un administrateur.")
        return cleaned

    def get_user(self):
        return self.user_cache


# ---------------------------------------------------------------------------
# Formulaire de vérification OTP
# ---------------------------------------------------------------------------

class OTPVerifyForm(forms.Form):
    """Formulaire de saisie du code OTP à 6 chiffres."""

    otp_code = forms.CharField(
        label="Code de vérification",
        max_length=6,
        min_length=6,
        widget=forms.TextInput(attrs={
            'placeholder': '• • • • • •',
            'autocomplete': 'one-time-code',
            'inputmode': 'numeric',
            'pattern': '[0-9]{6}',
            'aria-label': 'Code OTP à 6 chiffres',
            'maxlength': '6',
        }),
        error_messages={
            'required': 'Le code de vérification est obligatoire.',
            'min_length': 'Le code doit contenir exactement 6 chiffres.',
            'max_length': 'Le code doit contenir exactement 6 chiffres.',
        },
    )

    def clean_otp_code(self):
        code = self.cleaned_data.get('otp_code', '').strip()
        if not code.isdigit():
            raise ValidationError("Le code ne doit contenir que des chiffres.")
        return code


# ---------------------------------------------------------------------------
# Formulaire "Mot de passe oublié"
# ---------------------------------------------------------------------------

class ForgotPasswordForm(forms.Form):
    email = forms.EmailField(
        label="Adresse e-mail",
        widget=forms.EmailInput(attrs={
            'placeholder': 'exemple@hopital.fr',
            'autocomplete': 'email',
            'aria-label': 'Adresse e-mail de votre compte',
        }),
        error_messages={
            'required': "L'adresse e-mail est obligatoire.",
            'invalid': "Adresse e-mail invalide.",
        },
    )


# ---------------------------------------------------------------------------
# Formulaire de réinitialisation de mot de passe
# ---------------------------------------------------------------------------

class ResetPasswordForm(forms.Form):
    password = forms.CharField(
        label="Nouveau mot de passe",
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Nouveau mot de passe sécurisé',
            'autocomplete': 'new-password',
            'aria-label': 'Nouveau mot de passe',
        }),
        validators=[validate_password_strength],
        error_messages={'required': 'Le nouveau mot de passe est obligatoire.'},
    )

    password_confirm = forms.CharField(
        label="Confirmer le nouveau mot de passe",
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Répéter le nouveau mot de passe',
            'autocomplete': 'new-password',
            'aria-label': 'Confirmation du nouveau mot de passe',
        }),
        error_messages={'required': 'Veuillez confirmer le nouveau mot de passe.'},
    )

    def clean(self):
        cleaned = super().clean()
        pwd  = cleaned.get('password')
        pwd2 = cleaned.get('password_confirm')
        if pwd and pwd2 and pwd != pwd2:
            self.add_error('password_confirm', "Les mots de passe ne correspondent pas.")
        return cleaned
