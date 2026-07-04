from django.db import models

from agents.models import AgentProfile


class ListingImage(models.Model):
    listing = models.ForeignKey(
        'Listing',
        on_delete=models.CASCADE,
        related_name='additional_images',
    )
    image = models.ImageField(
        upload_to='listing_images/additional/',
        blank=True,
        null=True,
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'listing_images'
        indexes = [
            models.Index(fields=['listing', 'created_at']),
        ]

    def __str__(self):
        return f"ListingImage({self.id})"


class Listing(models.Model):
    STATUS_DRAFT = 'draft'
    STATUS_ACTIVE = 'active'
    STATUS_SOLD = 'sold'
    STATUS_INACTIVE = 'inactive'

    STATUS_CHOICES = [
        (STATUS_DRAFT, 'Draft'),
        (STATUS_ACTIVE, 'Active'),
        (STATUS_SOLD, 'Sold'),
        (STATUS_INACTIVE, 'Inactive'),
    ]

    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, default='')

    agent = models.ForeignKey(
        AgentProfile,
        on_delete=models.PROTECT,
        related_name='listings',
    )

    # Property details
    PROPERTY_TYPE_APARTMENT = 'apartment'
    PROPERTY_TYPE_STUDIO = 'studio'
    PROPERTY_TYPE_INDIVIDUAL_HOUSE = 'house'
    PROPERTY_TYPE_COMMERCIAL = 'commercial'

    PROPERTY_TYPE_CHOICES = [
        (PROPERTY_TYPE_APARTMENT, 'Apartment'),
        (PROPERTY_TYPE_STUDIO, 'Studio'),
        (PROPERTY_TYPE_INDIVIDUAL_HOUSE, 'House'),
        (PROPERTY_TYPE_COMMERCIAL, 'Commercial'),
    ]

    property_type = models.CharField(max_length=40, choices=PROPERTY_TYPE_CHOICES, default=PROPERTY_TYPE_APARTMENT)

    # Minimal location fields (extend later)
    city = models.CharField(max_length=120, blank=True, default='')
    area = models.CharField(max_length=120, blank=True, default='')
    address_line = models.CharField(max_length=255, blank=True, default='')

    price = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    deposit = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    location_google_maps_link = models.URLField(max_length=500, blank=True, default='')


    bedrooms = models.PositiveIntegerField(default=1)
    bathrooms = models.PositiveIntegerField(default=1)

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_DRAFT)



    image = models.ImageField(
        upload_to='listing_images/',
        blank=True,
        null=True,
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


    class Meta:
        db_table = 'listings'
        indexes = [
            models.Index(fields=['status', 'city']),
            models.Index(fields=['agent', 'status']),
        ]

    def __str__(self):
        return self.title
