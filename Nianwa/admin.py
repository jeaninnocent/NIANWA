from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.utils.translation import gettext_lazy as _

from .models import OTPToken, PasswordResetToken, User


# ---------------------------------------------------------------------------
# Admin : User personnalisé
# ---------------------------------------------------------------------------

@admin.register(User)
class UserAdmin(BaseUserAdmin):
    ordering        = ['email']
    list_display    = ['email', 'first_name', 'last_name', 'is_active', 'is_2fa_enabled', 'date_joined']
    list_filter     = ['is_active', 'is_staff', 'is_2fa_enabled']
    search_fields   = ['email', 'first_name', 'last_name', 'phone']

    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        (_('Informations personnelles'), {'fields': ('first_name', 'last_name', 'phone')}),
        (_('Sécurité'), {'fields': ('is_2fa_enabled',)}),
        (_('Permissions'), {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        (_('Dates'), {'fields': ('last_login', 'date_joined')}),
    )

    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'first_name', 'last_name', 'phone', 'password1', 'password2', 'is_2fa_enabled'),
        }),
    )

    readonly_fields = ['date_joined', 'last_login']


# ---------------------------------------------------------------------------
# Admin : OTP Token
# ---------------------------------------------------------------------------

@admin.register(OTPToken)
class OTPTokenAdmin(admin.ModelAdmin):
    list_display  = ['user', 'code', 'created_at', 'expires_at', 'is_used']
    list_filter   = ['is_used']
    search_fields = ['user__email', 'code']
    readonly_fields = ['code', 'created_at', 'expires_at']


# ---------------------------------------------------------------------------
# Admin : Password Reset Token
# ---------------------------------------------------------------------------

@admin.register(PasswordResetToken)
class PasswordResetTokenAdmin(admin.ModelAdmin):
    list_display  = ['user', 'created_at', 'expires_at', 'is_used']
    list_filter   = ['is_used']
    search_fields = ['user__email']
    readonly_fields = ['token', 'created_at', 'expires_at']
