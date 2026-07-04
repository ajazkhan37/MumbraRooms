from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse

from agents.models import AgentProfile
from leads.models import Lead
from listings.models import Listing
from django.views.decorators.http import require_http_methods


def _get_agent_or_redirect(request):
    if not getattr(request.user, 'is_agent', lambda: False)():
        return redirect('login')
    try:
        return AgentProfile.objects.get(user=request.user)
    except AgentProfile.DoesNotExist:
        return redirect('login')


@login_required
def lead_detail(request, pk):
    """Lead detail page.

    - Admin/staff can view any lead.
    - Agent can view only leads belonging to their own listings.
    """
    agent = _get_agent_or_redirect(request)

    if isinstance(agent, AgentProfile):
        # Agent: limit to their listings
        lead = get_object_or_404(
            Lead.objects.select_related('listing', 'agent'),
            pk=pk,
            agent=agent,
        )
    else:
        # If redirect('login') returned
        return agent

    return render(request, 'leads/lead_detail.html', {'lead': lead})


@require_http_methods(["GET", "POST"])
def post_property(request):
    """Public form to request a free property listing."""

    if request.method == "POST":
        name = (request.POST.get("name") or "").strip()
        mobile = (request.POST.get("mobile") or "").strip()
        area = (request.POST.get("area") or "").strip()
        property_type = (request.POST.get("property_type") or "").strip()
        looking_to = (request.POST.get("looking_to") or "").strip()
        message = (request.POST.get("message") or "").strip()

        if not name:
            messages.error(request, "Name is required.")
        elif not mobile:
            messages.error(request, "Mobile is required.")
        elif not area:
            messages.error(request, "Area is required.")
        elif not property_type:
            messages.error(request, "Property type is required.")
        elif not looking_to:
            messages.error(request, "Looking to is required.")
        else:
            # Save request (PropertyListingRequest already exists in leads.models)
            from leads.models import PropertyListingRequest
            PropertyListingRequest.objects.create(
                name=name,
                mobile=mobile,
                area=area,
                property_type=property_type,
                looking_to=looking_to,
                message=message or "",
            )
            messages.success(request, "Thanks! Your property request has been submitted successfully.")
            return redirect('post_property')

    from leads.models import PropertyListingRequest

    return render(
        request,
        'post_property.html',
        {
            'form_property_type_choices': PropertyListingRequest.PROPERTY_TYPE_CHOICES,
            'form_looking_to_choices': PropertyListingRequest.LOOKING_TO_CHOICES,
        },
    )


@login_required
def agent_leads_list(request):

    """Optional: list view for agents (not required by task spec)."""
    agent = _get_agent_or_redirect(request)
    if not isinstance(agent, AgentProfile):
        return agent

    leads = Lead.objects.filter(agent=agent).select_related('listing', 'agent').order_by('-created_at')
    return render(request, 'leads/leads_list.html', {'leads': leads, 'agent': agent})

