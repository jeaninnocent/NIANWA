import secrets

from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_http_methods

from .forms import (
    ForgotPasswordForm,
    LoginForm,
    OTPVerifyForm,
    RegisterForm,
    ResetPasswordForm,
)
from .models import OTPToken, PasswordResetToken, User


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

SESSION_KEY_2FA_USER = '_2fa_pending_user_id'
SESSION_KEY_REMEMBER = '_2fa_remember_me'


def _send_otp(user: User, otp_token: OTPToken):
    """
    Envoie le code OTP par e-mail à l'utilisateur.
    En développement (EMAIL_BACKEND=console), le mail s'affiche dans le terminal.
    En production, configurer les variables SMTP dans settings.py.
    """
    subject = "🔐 Votre code de vérification NianwaSafe"

    message_text = (
        f"Bonjour {user.first_name},\n\n"
        f"Votre code de vérification NianwaSafe est :\n\n"
        f"    {otp_token.code}\n\n"
        f"Ce code est valable pendant 10 minutes.\n"
        f"Si vous n'avez pas demandé ce code, ignorez cet e-mail.\n\n"
        f"— L'équipe NianwaSafe"
    )

    message_html = f"""
    <div style="font-family:'Segoe UI',Arial,sans-serif;max-width:480px;margin:0 auto;
                background:#ffffff;border-radius:12px;overflow:hidden;
                box-shadow:0 4px 20px rgba(0,0,0,0.08);">
      <div style="background:linear-gradient(135deg,#4361ee,#3f37c9);padding:32px;text-align:center;">
        <h1 style="color:#fff;margin:0;font-size:22px;letter-spacing:-0.5px;">
          &#x1F493; NianwaSafe
        </h1>
        <p style="color:rgba(255,255,255,0.8);margin:8px 0 0;font-size:14px;">
          Vérification en deux étapes
        </p>
      </div>
      <div style="padding:36px 32px;">
        <p style="color:#2b2d42;font-size:15px;margin:0 0 8px;">
          Bonjour <strong>{user.first_name}</strong>,
        </p>
        <p style="color:#8d99ae;font-size:14px;margin:0 0 28px;line-height:1.6;">
          Utilisez le code ci-dessous pour finaliser votre connexion.
          Il est valable <strong>10 minutes</strong>.
        </p>
        <div style="background:#edf2f4;border-radius:10px;padding:24px;text-align:center;
                    margin-bottom:28px;">
          <span style="font-size:40px;font-weight:800;letter-spacing:12px;
                       color:#4361ee;font-family:monospace;">
            {otp_token.code}
          </span>
        </div>
        <p style="color:#8d99ae;font-size:12.5px;text-align:center;margin:0;line-height:1.6;">
          Si vous n'avez pas tenté de vous connecter, ignorez cet e-mail.<br>
          Ne partagez jamais ce code avec personne.
        </p>
      </div>
      <div style="background:#f8f9fa;padding:16px;text-align:center;
                  border-top:1px solid #e2e8f0;">
        <p style="color:#8d99ae;font-size:11.5px;margin:0;">
          © 2026 NianwaSafe — Plateforme de surveillance cardiaque
        </p>
      </div>
    </div>
    """

    try:
        send_mail(
            subject=subject,
            message=message_text,
            from_email=None,          # utilise DEFAULT_FROM_EMAIL des settings
            recipient_list=[user.email],
            html_message=message_html,
            fail_silently=False,
        )
    except Exception as e:
        # En cas d'échec SMTP, on logue l'erreur sans bloquer l'utilisateur
        import logging
        logging.getLogger(__name__).error(
            "Échec envoi OTP à %s : %s", user.email, e
        )


# ---------------------------------------------------------------------------
# Vues publiques (non authentifiées)
# ---------------------------------------------------------------------------

@never_cache
@require_http_methods(['GET', 'POST'])
def register_view(request):
    """Inscription d'un nouvel utilisateur."""
    if request.user.is_authenticated:
        return redirect('dashboard')

    form = RegisterForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        user = form.save()
        messages.success(
            request,
            f"Bienvenue, {user.first_name} ! Votre compte a été créé avec succès. Connectez-vous."
        )
        return redirect('login')

    return render(request, 'Nianwa/register.html', {'form': form})


@never_cache
@require_http_methods(['GET', 'POST'])
def login_view(request):
    """Connexion : validation des identifiants puis redirection vers 2FA."""
    if request.user.is_authenticated:
        return redirect('dashboard')

    form = LoginForm(request, request.POST or None)

    if request.method == 'POST' and form.is_valid():
        user        = form.get_user()
        remember_me = form.cleaned_data.get('remember_me', False)

        if user.is_2fa_enabled:
            # Créer et envoyer le code OTP par e-mail
            otp = OTPToken.objects.create(user=user)
            _send_otp(user, otp)

            # Stocker l'ID utilisateur en session (pré-authentification)
            request.session[SESSION_KEY_2FA_USER]  = user.pk
            request.session[SESSION_KEY_REMEMBER]  = remember_me

            messages.info(
                request,
                f"Un code de vérification à 6 chiffres a été envoyé à <strong>{user.email}</strong>. "
                f"Vérifiez votre boîte mail (et vos spams si besoin)."
            )
            return redirect('verify_2fa')
        else:
            # 2FA désactivé : connexion directe
            login(request, user)
            _set_session_expiry(request, remember_me)
            messages.success(request, f"Bonjour, Dr. {user.last_name} !")
            return redirect(_get_next(request) or 'dashboard')

    return render(request, 'Nianwa/login.html', {'form': form})


def _set_session_expiry(request, remember_me: bool):
    """Durée de session : 30 jours si 'Se souvenir de moi', sinon session navigateur."""
    if remember_me:
        request.session.set_expiry(60 * 60 * 24 * 30)  # 30 jours
    else:
        request.session.set_expiry(0)  # fermeture du navigateur


def _get_next(request):
    next_url = request.GET.get('next') or request.POST.get('next', '')
    # Sécurité : rejeter les URLs externes
    if next_url and next_url.startswith('/') and not next_url.startswith('//'):
        return next_url
    return None


@never_cache
@require_http_methods(['GET', 'POST'])
def verify_2fa_view(request):
    """Vérification du code OTP à 6 chiffres."""
    user_id = request.session.get(SESSION_KEY_2FA_USER)
    if not user_id:
        return redirect('login')

    user = get_object_or_404(User, pk=user_id, is_active=True)
    form = OTPVerifyForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        code = form.cleaned_data['otp_code']

        # Récupérer le dernier token valide
        otp = (
            OTPToken.objects.filter(user=user, is_used=False)
            .order_by('-created_at')
            .first()
        )

        if otp and otp.is_valid and otp.code == code:
            otp.consume()

            # Nettoyer les clés temporaires de session
            remember_me = request.session.pop(SESSION_KEY_REMEMBER, False)
            del request.session[SESSION_KEY_2FA_USER]

            login(request, user)
            _set_session_expiry(request, remember_me)
            messages.success(request, f"Bienvenue, Dr. {user.last_name} !")
            return redirect('dashboard')
        else:
            if otp and not otp.is_valid:
                form.add_error('otp_code', "Ce code a expiré. Veuillez vous reconnecter pour en recevoir un nouveau.")
            else:
                form.add_error('otp_code', "Code OTP invalide. Vérifiez le code et réessayez.")

    return render(request, 'Nianwa/verify_2fa.html', {
        'form': form,
        'user_email': user.email,
    })


@never_cache
@require_http_methods(['GET', 'POST'])
def resend_otp_view(request):
    """Renvoyer un nouveau code OTP."""
    user_id = request.session.get(SESSION_KEY_2FA_USER)
    if not user_id:
        return redirect('login')

    user = get_object_or_404(User, pk=user_id, is_active=True)

    # Invalider les anciens tokens
    OTPToken.objects.filter(user=user, is_used=False).update(is_used=True)

    # Créer un nouveau token
    otp = OTPToken.objects.create(user=user)
    _send_otp(user, otp)

    messages.info(
        request,
        f"Un nouveau code a été envoyé à <strong>{user.email}</strong>. "
        f"Vérifiez votre boîte mail."
    )
    return redirect('verify_2fa')


@require_http_methods(['GET', 'POST'])
def forgot_password_view(request):
    """Demande de réinitialisation de mot de passe."""
    form = ForgotPasswordForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        email = form.cleaned_data['email'].lower().strip()
        # Toujours afficher le même message (évite l'énumération de comptes)
        messages.success(
            request,
            "Si un compte existe pour cet e-mail, un lien de réinitialisation a été envoyé."
        )
        try:
            user  = User.objects.get(email=email, is_active=True)
            token = secrets.token_urlsafe(48)
            PasswordResetToken.objects.create(user=user, token=token)

            # Construire l'URL de reset
            reset_url = request.build_absolute_uri(
                f'/auth/reset-password/{token}/'
            )

            subject = "🔑 Réinitialisation de votre mot de passe NianwaSafe"

            message_text = (
                f"Bonjour {user.first_name},\n\n"
                f"Vous avez demandé la réinitialisation de votre mot de passe.\n"
                f"Cliquez sur le lien ci-dessous (valable 1 heure) :\n\n"
                f"{reset_url}\n\n"
                f"Si vous n'avez pas fait cette demande, ignorez cet e-mail.\n\n"
                f"— L'équipe NianwaSafe"
            )

            message_html = f"""
            <div style="font-family:'Segoe UI',Arial,sans-serif;max-width:480px;margin:0 auto;
                        background:#ffffff;border-radius:12px;overflow:hidden;
                        box-shadow:0 4px 20px rgba(0,0,0,0.08);">
              <div style="background:linear-gradient(135deg,#4361ee,#3f37c9);padding:32px;text-align:center;">
                <h1 style="color:#fff;margin:0;font-size:22px;">&#x1F493; NianwaSafe</h1>
                <p style="color:rgba(255,255,255,0.8);margin:8px 0 0;font-size:14px;">
                  Réinitialisation du mot de passe
                </p>
              </div>
              <div style="padding:36px 32px;">
                <p style="color:#2b2d42;font-size:15px;margin:0 0 8px;">
                  Bonjour <strong>{user.first_name}</strong>,
                </p>
                <p style="color:#8d99ae;font-size:14px;margin:0 0 28px;line-height:1.6;">
                  Cliquez sur le bouton ci-dessous pour créer un nouveau mot de passe.
                  Ce lien est valable <strong>1 heure</strong>.
                </p>
                <div style="text-align:center;margin-bottom:28px;">
                  <a href="{reset_url}"
                     style="display:inline-block;background:#4361ee;color:#fff;
                            text-decoration:none;padding:14px 32px;border-radius:8px;
                            font-size:15px;font-weight:600;">
                    Réinitialiser mon mot de passe
                  </a>
                </div>
                <p style="color:#8d99ae;font-size:12px;text-align:center;margin:0;
                           word-break:break-all;">
                  Ou copiez ce lien : <a href="{reset_url}" style="color:#4361ee;">{reset_url}</a>
                </p>
                <p style="color:#8d99ae;font-size:12.5px;text-align:center;margin:20px 0 0;">
                  Si vous n'avez pas fait cette demande, ignorez simplement cet e-mail.
                </p>
              </div>
              <div style="background:#f8f9fa;padding:16px;text-align:center;border-top:1px solid #e2e8f0;">
                <p style="color:#8d99ae;font-size:11.5px;margin:0;">
                  © 2026 NianwaSafe — Plateforme de surveillance cardiaque
                </p>
              </div>
            </div>
            """

            try:
                send_mail(
                    subject=subject,
                    message=message_text,
                    from_email=None,
                    recipient_list=[user.email],
                    html_message=message_html,
                    fail_silently=False,
                )
            except Exception as e:
                import logging
                logging.getLogger(__name__).error(
                    "Échec envoi reset password à %s : %s", user.email, e
                )

        except User.DoesNotExist:
            pass  # Ne rien révéler

        return redirect('forgot_password')

    return render(request, 'Nianwa/forgot_password.html', {'form': form})


@require_http_methods(['GET', 'POST'])
def reset_password_view(request, token):
    """Réinitialisation effective du mot de passe via token."""
    reset_token = get_object_or_404(PasswordResetToken, token=token)

    if not reset_token.is_valid:
        messages.error(request, "Ce lien de réinitialisation est expiré ou déjà utilisé.")
        return redirect('forgot_password')

    form = ResetPasswordForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        user = reset_token.user
        user.set_password(form.cleaned_data['password'])
        user.save(update_fields=['password'])

        reset_token.is_used = True
        reset_token.save(update_fields=['is_used'])

        messages.success(request, "Votre mot de passe a été mis à jour. Connectez-vous.")
        return redirect('login')

    return render(request, 'Nianwa/reset_password.html', {'form': form, 'token': token})


# ---------------------------------------------------------------------------
# Déconnexion
# ---------------------------------------------------------------------------

@login_required
def logout_view(request):
    logout(request)
    messages.success(request, "Vous avez été déconnecté avec succès.")
    return redirect('login')


@login_required
@require_http_methods(['POST'])
def upload_avatar(request):
    """Mise à jour de la photo de profil."""
    avatar_file = request.FILES.get('avatar')
    if not avatar_file:
        messages.error(request, "Aucun fichier sélectionné.")
        return redirect('parametres')

    # Validation : type et taille (max 2 Mo)
    allowed_types = ['image/jpeg', 'image/png', 'image/gif', 'image/webp']
    if avatar_file.content_type not in allowed_types:
        messages.error(request, "Format non supporté. Utilisez JPEG, PNG, GIF ou WebP.")
        return redirect('parametres')

    if avatar_file.size > 2 * 1024 * 1024:  # 2 Mo
        messages.error(request, "L'image ne doit pas dépasser 2 Mo.")
        return redirect('parametres')

    # Supprimer l'ancienne photo si elle existe
    user = request.user
    if user.avatar:
        try:
            user.avatar.delete(save=False)
        except Exception:
            pass

    user.avatar = avatar_file
    user.save(update_fields=['avatar'])
    messages.success(request, "Photo de profil mise à jour avec succès !")
    return redirect('parametres')


# ---------------------------------------------------------------------------
# Vues protégées (dashboard applicatif)
# ---------------------------------------------------------------------------

@login_required
def dashboard(request):
    return render(request, 'Nianwa/dashboard.html')


@login_required
def analyse(request):
    return render(request, 'Nianwa/analyse.html')


@login_required
def capteurs(request):
    return render(request, 'Nianwa/capteurs.html')


@login_required
def alertes(request):
    return render(request, 'Nianwa/alertes.html')


@login_required
def patients(request):
    return render(request, 'Nianwa/patients.html')


@login_required
def parametres(request):
    return render(request, 'Nianwa/parametres.html')
