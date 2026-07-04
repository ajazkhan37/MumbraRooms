from django.contrib import admin
from django.contrib.auth import get_user_model

from agents.models import AgentProfile

User = get_user_model()


@admin.register(AgentProfile)
class AgentProfileAdmin(admin.ModelAdmin):
    model = AgentProfile

    formfield_overrides = {
        'profile_photo': {'widget': admin.widgets.AdminFileWidget},
    }


    list_display = (
        'id',
        'full_name',
        'agency_name',
        'phone',
        'whatsapp',
        'user_username',
        'is_active',
        'created_at',
        'updated_at',
    )

    list_editable = (
        'full_name',
        'agency_name',
        'phone',
        'whatsapp',
        'is_active',
    )



    list_filter = ('is_active', 'created_at', 'updated_at')

    search_fields = (
        'full_name',
        'agency_name',
        'phone',
        'whatsapp',
        'user__username',
        'user__email',
        'user__first_name',
        'user__last_name',
    )


    readonly_fields = ('created_at', 'updated_at')

    fieldsets = (
        (
            'Agent account',
            {
                'fields': (
                    'user',
                    'full_name',
                    'phone',
                    'whatsapp',
                    'agency_name',
                    'about',
                    'experience',
                    'profile_photo',
                    'is_active',
                )
            },
        ),


        (
            'Timestamps',
            {
                'fields': ('created_at', 'updated_at'),
            },
        ),
    )

    @admin.display(description='Username')
    def user_username(self, obj: AgentProfile):
        return getattr(obj.user, 'username', None)


# --- Admin password helpers ---
# Passwords cannot be viewed, but Django admin can set/change them via UserAdmin.
# Since the User model is registered in accounts/admin.py (DjangoUserAdmin),
# this AgentProfile admin focuses on enable/disable + linkage.

