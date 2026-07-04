from django.contrib import admin
from django.utils.translation import gettext_lazy as _

from listings.models import Listing, ListingImage


class ListingImageInline(admin.TabularInline):
    model = ListingImage
    extra = 1

    readonly_fields = ('created_at',)



@admin.register(Listing)
class ListingAdmin(admin.ModelAdmin):
    inlines = [ListingImageInline]

    model = Listing

    list_display = (
        'id',
        'title',
        'property_type',
        'status',
        'agent_name',
        'city',
        'price',
        'image_thumbnail',
        'created_at',
        'updated_at',
    )


    list_filter = (
        'status',
        'property_type',
        'city',
        'created_at',
        'updated_at',
    )

    search_fields = (
        'title',
        'description',
        'city',
        'agent__full_name',
        'agent__company_name',
        'agent__user__username',
        'agent__user__email',
    )

    readonly_fields = ('created_at', 'updated_at')

    fieldsets = (
        (
            None,
            {
                'fields': (
                    'title',
                    'description',
                    'agent',
                    'property_type',
                )
            },
        ),
        (
            _('Media'),
            {
                'fields': ('image',),
            },
        ),
        (
            _('Location & pricing'),
            {
                'fields': (
                    'city',
                    'area',
                    'address_line',
                    'price',
                    'deposit',
                    'location_google_maps_link',
                    'bedrooms',
                    'bathrooms',
                )
            },
        ),
        (
            _('Status'),
            {
                'fields': ('status',),
            },
        ),
        (
            _('Timestamps'),
            {
                'fields': ('created_at', 'updated_at'),
            },
        ),
    )


    actions = ['approve_listings', 'reject_listings']

    @admin.action(description='Approve selected listings (set status = Active)')
    def approve_listings(self, request, queryset):
        queryset.update(status=Listing.STATUS_ACTIVE)

    @admin.action(description='Reject selected listings (set status = Draft)')
    def reject_listings(self, request, queryset):
        queryset.update(status=Listing.STATUS_DRAFT)


    @admin.display(description='Image')
    def image_thumbnail(self, obj: Listing):
        if not getattr(obj, 'image', None):
            return None
        return f"<img src='{obj.image.url}' style='max-width: 60px; max-height: 40px; object-fit: cover;' />"

    image_thumbnail.allow_tags = True
    image_thumbnail.short_description = 'Image'

    @admin.display(description='Agent')
    def agent_name(self, obj: Listing):
        return getattr(getattr(obj, 'agent', None), 'full_name', None)


