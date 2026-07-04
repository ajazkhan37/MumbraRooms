from django.contrib import admin
from django.utils.translation import gettext_lazy as _

from leads.models import Lead, PropertyListingRequest



@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    model = Lead

    list_display = (
        'id',
        'full_name',
        'email',
        'phone',
        'listing_title',
        'agent_name',
        'status',
        'is_active',
        'created_at',
        'updated_at',
    )

    list_filter = ('status', 'is_active', 'created_at', 'updated_at')

    search_fields = (
        'full_name',
        'email',
        'phone',
        'message',
        'listing__title',
        'agent__full_name',
        'agent__company_name',
        'agent__user__username',
    )

    readonly_fields = ('created_at', 'updated_at')

    fieldsets = (
        (
            None,
            {
                'fields': (
                    'listing',
                    'agent',
                    'full_name',
                    'email',
                    'phone',
                    'message',
                )
            },
        ),
        (
            _('Lifecycle'),
            {
                'fields': (
                    'status',
                    'is_active',
                )
            },
        ),
        (
            _('Timestamps'),
            {
                'fields': ('created_at', 'updated_at'),
            },
        ),
    )

    actions = ['activate_leads', 'deactivate_leads']

    @admin.action(description='Activate selected leads (is_active = True)')
    def activate_leads(self, request, queryset):
        queryset.update(is_active=True)

    @admin.action(description='Deactivate selected leads (is_active = False)')
    def deactivate_leads(self, request, queryset):
        queryset.update(is_active=False)

    @admin.display(description='Listing')
    def listing_title(self, obj: Lead):
        return getattr(getattr(obj, 'listing', None), 'title', None)

    @admin.display(description='Agent')
    def agent_name(self, obj: Lead):
        return getattr(getattr(obj, 'agent', None), 'full_name', None)


@admin.register(PropertyListingRequest)
class PropertyListingRequestAdmin(admin.ModelAdmin):
    model = PropertyListingRequest

    list_display = (
        'id',
        'name',
        'mobile',
        'area',
        'property_type',
        'looking_to',
        'status',
        'created_at',
    )

    list_filter = ('status', 'created_at')

    search_fields = (
        'name',
        'mobile',
        'area',
        'message',
    )

    readonly_fields = ('created_at',)


