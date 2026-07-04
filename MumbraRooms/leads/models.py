from django.db import models

from agents.models import AgentProfile
from listings.models import Listing


class Lead(models.Model):
    # Lead lifecycle for the agent dashboard
    STATUS_NEW = 'new'
    STATUS_CONTACTED = 'contacted'
    STATUS_VISIT_SCHEDULED = 'visit_scheduled'
    STATUS_CLOSED = 'closed'
    STATUS_NOT_INTERESTED = 'not_interested'

    STATUS_CHOICES = [
        (STATUS_NEW, 'New'),
        (STATUS_CONTACTED, 'Contacted'),
        (STATUS_VISIT_SCHEDULED, 'Visit Scheduled'),
        (STATUS_CLOSED, 'Closed'),
        (STATUS_NOT_INTERESTED, 'Not Interested'),
    ]

    listing = models.ForeignKey(
        Listing,
        on_delete=models.CASCADE,
        related_name='leads',
    )

    # Lead may be associated with the agent that owns the listing
    agent = models.ForeignKey(
        AgentProfile,
        on_delete=models.PROTECT,
        related_name='leads',
    )

    full_name = models.CharField(max_length=200)
    email = models.EmailField(blank=True, default='')
    phone = models.CharField(max_length=30, blank=True, default='')

    message = models.TextField(blank=True, default='')

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_NEW)

    # Whether the lead is eligible for contact / followups
    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'leads'
        indexes = [
            models.Index(fields=['status', 'created_at']),
            models.Index(fields=['agent', 'status']),
        ]

    def __str__(self):
        return f"{self.full_name} - {self.listing_id}"


class PropertyListingRequest(models.Model):
    STATUS_NEW = 'new'
    STATUS_CONTACTED = 'contacted'
    STATUS_APPROVED = 'approved'
    STATUS_REJECTED = 'rejected'

    STATUS_CHOICES = [
        (STATUS_NEW, 'New'),
        (STATUS_CONTACTED, 'Contacted'),
        (STATUS_APPROVED, 'Approved'),
        (STATUS_REJECTED, 'Rejected'),
    ]

    PROPERTY_TYPE_ROOM = 'room'
    PROPERTY_TYPE_FLAT = 'flat'
    PROPERTY_TYPE_SHOP = 'shop'
    PROPERTY_TYPE_OFFICE = 'office'
    PROPERTY_TYPE_COMMERCIAL = 'commercial'

    PROPERTY_TYPE_CHOICES = [
        (PROPERTY_TYPE_ROOM, 'Room'),
        (PROPERTY_TYPE_FLAT, 'Flat'),
        (PROPERTY_TYPE_SHOP, 'Shop'),
        (PROPERTY_TYPE_OFFICE, 'Office'),
        (PROPERTY_TYPE_COMMERCIAL, 'Commercial'),
    ]

    LOOKING_TO_RENT = 'rent'
    LOOKING_TO_SELL = 'sell'

    LOOKING_TO_CHOICES = [
        (LOOKING_TO_RENT, 'Rent'),
        (LOOKING_TO_SELL, 'Sell'),
    ]

    name = models.CharField(max_length=200)
    mobile = models.CharField(max_length=30)
    area = models.CharField(max_length=200)

    property_type = models.CharField(max_length=30, choices=PROPERTY_TYPE_CHOICES)
    looking_to = models.CharField(max_length=10, choices=LOOKING_TO_CHOICES)

    message = models.TextField(blank=True, default='')

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_NEW)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'property_listing_requests'
        indexes = [
            models.Index(fields=['status', 'created_at']),
        ]

    def __str__(self):
        return f"{self.name} ({self.mobile}) - {self.get_status_display()}"
