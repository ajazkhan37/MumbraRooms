from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    ROLE_ADMIN = 'admin'
    ROLE_AGENT = 'agent'

    ROLE_CHOICES = [
        (ROLE_ADMIN, 'Admin'),
        (ROLE_AGENT, 'Agent'),
    ]

    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default=ROLE_AGENT)

    # For agent accounts, tie to a specific agent profile (optional until created)
    # Agent profile will be managed by Admin.

    def is_admin(self):
        return self.role == self.ROLE_ADMIN

    def is_agent(self):
        # Role is stored in the DB.
        role = getattr(self, 'role', None)
        return role == self.ROLE_AGENT

    class Meta:
        db_table = 'accounts_user'



