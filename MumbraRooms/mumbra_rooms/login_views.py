from django.contrib.auth import get_user_model
from django.contrib.auth.views import LoginView
from django.urls import reverse_lazy

from agents.models import AgentProfile


User = get_user_model()


class RoleBasedLoginView(LoginView):
    """Redirect users after login based on account role.

    Expected behavior:
    - Superuser/staff -> /admin/
    - Agent (has AgentProfile) -> /agent/dashboard/
    - Normal users -> /
    """

    def get_success_url(self):
        user = self.request.user

        has_profile = AgentProfile.objects.filter(user=user).exists()

        # TEMP DEBUG (remove after verification)
        print(
            "RoleBasedLoginView.get_success_url DEBUG:",
            "user.username=", getattr(user, "username", None),
            "is_superuser=", getattr(user, "is_superuser", None),
            "is_staff=", getattr(user, "is_staff", None),
            "has_agent_profile=", has_profile,
        )

        # Superuser/staff always go to admin
        if getattr(user, "is_superuser", False) or getattr(user, "is_staff", False):
            print("RoleBasedLoginView.get_success_url DEBUG RETURN:", "/admin/")
            return reverse_lazy("admin:index")

        # Agents go to dashboard (derive agent-ness from profile existence)
        if has_profile:
            print("RoleBasedLoginView.get_success_url DEBUG RETURN:", "/agent/dashboard/")
            return "/agent/dashboard/"

        # Default: home
        print("RoleBasedLoginView.get_success_url DEBUG RETURN:", "/")
        return "/"



