from django.urls import include, path

from agents.views import agent_dashboard, export_recent_leads_excel, agent_profile

urlpatterns = [
    path('dashboard/', agent_dashboard, name='agent_dashboard'),
    path('dashboard/export-leads/', export_recent_leads_excel, name='export_recent_leads_excel'),

    # Agent profile
    path('profile/', agent_profile, name='agent_profile'),

    # Listings
    path('listings/', include('listings.urls')),
]









