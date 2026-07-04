import datetime
import io

from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.urls import reverse

from agents.forms import AgentProfileForm
from agents.models import AgentProfile
from leads.export import build_leads_workbook, default_export_filename
from leads.models import Lead
from listings.models import Listing
from subscriptions.models import Subscription


def _get_agent_or_redirect(request):
    if not getattr(request.user, 'is_agent', lambda: False)():
        return redirect('login')
    try:
        return AgentProfile.objects.get(user=request.user)
    except AgentProfile.DoesNotExist:
        return redirect('login')


@login_required
def agent_dashboard(request):
    agent = _get_agent_or_redirect(request)
    if not isinstance(agent, AgentProfile):
        return agent

    total_listings = Listing.objects.filter(agent=agent).count()
    total_leads = Lead.objects.filter(agent=agent).count()

    latest_sub = (
        Subscription.objects.filter(agent=agent)
        .order_by('-end_date', '-created_at')
        .select_related('plan')
        .first()
    )

    subscription_status = 'None'
    if latest_sub:
        subscription_status = f"{latest_sub.status} ({latest_sub.plan.name})"

    recent_leads = (
        Lead.objects.filter(agent=agent)
        .select_related('listing')
        .order_by('-created_at')[:5]
    )

    context = {
        'agent': agent,
        'total_listings': total_listings,
        'total_leads': total_leads,
        'subscription_status': subscription_status,
        'recent_leads': recent_leads,
    }
    return render(request, 'agents/dashboard.html', context)


@login_required
def export_recent_leads_excel(request):
    """Export latest (max 5) leads for logged-in agent as an Excel file."""
    agent = _get_agent_or_redirect(request)
    if not isinstance(agent, AgentProfile):
        return agent

    leads = (
        Lead.objects.filter(agent=agent)
        .select_related('listing')
        .order_by('-created_at')[:5]
    )

    wb = build_leads_workbook(leads)

    buffer = io.BytesIO()
    wb.save(buffer)
    buffer.seek(0)

    filename = default_export_filename(datetime.date.today())
    response = HttpResponse(
        buffer.read(),
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
    )
    response['Content-Disposition'] = f'attachment; filename="{filename}"'
    return response


@login_required
def agent_profile(request):
    agent = _get_agent_or_redirect(request)
    if not isinstance(agent, AgentProfile):
        return agent

    if request.method == 'POST':
        # Handle delete photo action separately
        if request.POST.get('delete_photo'):
            # Delete file from storage if present
            if agent.profile_photo:
                agent.profile_photo.delete(save=False)
            agent.profile_photo = None
            agent.save(update_fields=['profile_photo'])
            return redirect(reverse('agent_profile'))

        form = AgentProfileForm(request.POST, request.FILES, instance=agent)
        if form.is_valid():
            form.save()
            return redirect(reverse('agent_profile'))

    else:
        form = AgentProfileForm(instance=agent)

    # Ensure extra email field is rendered with the User email.
    if hasattr(form, 'fields') and 'email' in form.fields:
        form.fields['email'].initial = getattr(agent.user, 'email', '')

    return render(request, 'agents/profile.html', {'agent': agent, 'form': form})





