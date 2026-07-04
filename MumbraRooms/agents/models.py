from django.conf import settings
from django.db import models


class AgentProfile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='agent_profile',
    )

    # Agent basics
    full_name = models.CharField(max_length=200)

    # Public contact fields
    phone = models.CharField(max_length=30, blank=True, default='')
    whatsapp = models.CharField(max_length=30, blank=True, default='')

    # Agency fields
    agency_name = models.CharField(max_length=200, blank=True, default='')
    about = models.TextField(blank=True, default='')
    experience = models.PositiveIntegerField(default=0)

    # Stored on AgentProfile
    profile_photo = models.ImageField(
        upload_to='agent_profiles/',
        blank=True,
        null=True,
    )

    # Helper property for forms/templates (email stored on related user)
    @property
    def email(self):
        return getattr(self.user, 'email', '')

    @email.setter
    def email(self, value):
        self.user.email = value
        self.user.save(update_fields=['email'])

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


    class Meta:
        db_table = 'agent_profiles'
        indexes = [
            models.Index(fields=['full_name']),
        ]

    def __str__(self):
        return self.full_name


