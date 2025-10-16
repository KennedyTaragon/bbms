from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.utils.translation import gettext_lazy as _
from .models import User, ActivityLog


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    """
    Custom admin panel for managing system users.
    Only the Super Admin should create users and reset passwords.
    """

    # Fields displayed in the user list
    list_display = ('username', 'get_full_name', 'role', 'phone', 'is_active', 'is_staff', 'date_joined')
    list_filter = ('role', 'is_active', 'is_staff', 'date_joined')
    search_fields = ('username', 'first_name', 'last_name', 'email', 'phone')
    ordering = ('-date_joined',)

    # Fieldsets for user detail view
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        (_('Personal Info'), {'fields': ('first_name', 'last_name', 'email', 'phone', 'profile_photo')}),
        (_('Role and Permissions'), {'fields': ('role', 'is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        (_('Important Dates'), {'fields': ('last_login', 'date_joined')}),
    )

    # Fields to show when adding a new user
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'password1', 'password2', 'first_name', 'last_name', 'email', 'phone', 'role', 'is_active'),
        }),
    )

    # Make passwords editable only by superusers
    def get_readonly_fields(self, request, obj=None):
        # Prevent non-superusers from editing passwords or roles
        if not request.user.is_superuser:
            return ['password', 'role', 'is_staff', 'is_superuser', 'groups', 'user_permissions']
        return []


@admin.register(ActivityLog)
class ActivityLogAdmin(admin.ModelAdmin):
    """
    Admin-only view for system activity logs.
    These logs are *not* exposed in the main UI.
    """
    list_display = ('user', 'action', 'timestamp', 'ip_address', 'short_details')
    list_filter = ('action', 'timestamp')
    search_fields = ('user__username', 'user__first_name', 'user__last_name', 'details')
    readonly_fields = ('user', 'action', 'timestamp', 'details', 'ip_address')
    ordering = ('-timestamp',)
    list_per_page = 30

    def has_add_permission(self, request):
        """Disallow manual addition of logs."""
        return False

    def has_change_permission(self, request, obj=None):
        """Prevent editing existing logs."""
        return False

    def short_details(self, obj):
        """Shorten details for list display."""
        return (obj.details[:50] + '...') if len(obj.details) > 50 else obj.details
    short_details.short_description = 'Details'
