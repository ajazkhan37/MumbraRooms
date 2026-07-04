from django import forms
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse

from agents.models import AgentProfile
from leads.models import Lead
from listings.models import Listing, ListingImage

MAX_ADDITIONAL_IMAGES = 8


class ListingForm(forms.ModelForm):
    additional_images = forms.FileField(
        required=False,
        help_text="Upload up to 8 additional images.",
    )

    class Meta:
        model = Listing

        fields = [
            "title",
            "property_type",
            "price",
            "deposit",
            "area",
            "description",
            "location_google_maps_link",
            "image",  # main image
            "additional_images",
        ]
        widgets = {
            "description": forms.Textarea(attrs={"rows": 4}),
        }


def _require_agent(request):
    """Return AgentProfile for the logged-in user or redirect to login."""
    if not getattr(request.user, "is_agent", lambda: False)():
        return redirect("login")
    try:
        return AgentProfile.objects.get(user=request.user)
    except AgentProfile.DoesNotExist:
        return redirect("login")


def _get_agent_or_redirect(request):
    return _require_agent(request)


def properties(request):
    listings = (
        Listing.objects.filter(status=Listing.STATUS_ACTIVE)
        .order_by("-updated_at", "-created_at")
    )
    return render(request, "listings/properties.html", {"listings": listings})


@login_required
def my_listings(request):
    agent = _get_agent_or_redirect(request)
    if not isinstance(agent, AgentProfile):
        return agent

    listings = Listing.objects.filter(agent=agent).order_by("-updated_at", "-created_at")
    return render(request, "listings/list.html", {"listings": listings, "agent": agent})


@login_required
def add_listing(request):
    agent = _get_agent_or_redirect(request)
    if not isinstance(agent, AgentProfile):
        return agent

    if request.method == "POST":
        form = ListingForm(request.POST, request.FILES)
        if form.is_valid():
            additional_files = request.FILES.getlist("additional_images")
            current_additional_count = 0

            if len(additional_files) + current_additional_count > MAX_ADDITIONAL_IMAGES:
                messages.error(request, "Maximum 8 additional images allowed.")
            else:
                with transaction.atomic():
                    listing = form.save(commit=False)
                    listing.agent = agent
                    listing.save()

                    for f in additional_files:
                        ListingImage.objects.create(listing=listing, image=f)

                messages.success(request, "Listing added successfully.")
                return redirect("/agent/listings/")
    else:
        form = ListingForm()

    return render(request, "listings/form.html", {"form": form, "mode": "add"})


@login_required
def edit_listing(request, pk):
    agent = _get_agent_or_redirect(request)
    if not isinstance(agent, AgentProfile):
        return agent

    listing = get_object_or_404(Listing, pk=pk, agent=agent)
    images_qs = listing.additional_images.all().order_by("-created_at")

    if request.method == "POST":
        form = ListingForm(request.POST, request.FILES, instance=listing)
        if form.is_valid():
            additional_files = request.FILES.getlist("additional_images")
            current_additional_count = images_qs.count()

            if len(additional_files) + current_additional_count > MAX_ADDITIONAL_IMAGES:
                messages.error(request, "Maximum 8 additional images allowed.")
            else:
                with transaction.atomic():
                    form.save()
                    for f in additional_files:
                        ListingImage.objects.create(listing=listing, image=f)

                messages.success(request, "Listing updated successfully.")
                return redirect("/agent/listings/")
    else:
        form = ListingForm(instance=listing)

    images_qs = listing.additional_images.all().order_by("-created_at")
    return render(
        request,
        "listings/form.html",
        {
            "form": form,
            "mode": "edit",
            "listing": listing,
            "images": images_qs,
            "images_count": images_qs.count(),
        },
    )


@login_required
def delete_listing(request, pk):
    agent = _get_agent_or_redirect(request)
    if not isinstance(agent, AgentProfile):
        return agent

    listing = get_object_or_404(Listing, pk=pk, agent=agent)

    if request.method == "POST":
        listing.delete()
        messages.success(request, "Listing deleted successfully.")
        return redirect("/agent/listings/")

    return render(request, "listings/confirm_delete.html", {"listing": listing})


@login_required
def delete_listing_image(request, pk, image_id):
    """Delete a single additional image from edit screen."""
    agent = _get_agent_or_redirect(request)
    if not isinstance(agent, AgentProfile):
        return agent

    listing = get_object_or_404(Listing, pk=pk, agent=agent)
    img = get_object_or_404(ListingImage, pk=image_id, listing=listing)

    if request.method == "POST":
        img.delete()
        messages.success(request, "Image deleted successfully.")

    return redirect(reverse("edit_listing", args=[pk]))


def property_detail(request, id):
    """Public property detail page (only active listings)."""
    listing = get_object_or_404(
        Listing.objects.select_related("agent"),
        id=id,
        status=Listing.STATUS_ACTIVE,
    )

    images = listing.additional_images.all().order_by("-created_at")
    main_image_url = listing.image.url if listing.image else ""

    # WhatsApp button URL (template-safe; no template urlencode needed)
    whatsapp_base = "https://wa.me/919321356472"

    # Optional message content
    price_int = int(listing.price) if listing.price is not None else 0
    whatsapp_message = (
        "Hello Mumbra Rooms,\n\n"
        "I am interested in this property.\n\n"
        f"Property: {listing.title}\n"
        f"Area: {listing.area}\n"
        f"Rent: ₹{price_int} / month\n"
        f"Property ID: {listing.id}\n\n"
        "Please connect me with the property owner/agent."
    )

    import urllib.parse

    whatsapp_url = f"{whatsapp_base}?text={urllib.parse.quote(whatsapp_message)}"

    return render(
        request,
        "listings/property_detail.html",
        {
            "listing": listing,
            "additional_images": images,
            "main_image_url": main_image_url,
            "whatsapp_url": whatsapp_url,
        },
    )


def property_enquiry(request, id):
    """Create a Lead from property enquiry (only for active listings)."""
    listing = get_object_or_404(
        Listing.objects.select_related("agent"),
        id=id,
        status=Listing.STATUS_ACTIVE,
    )

    if request.method != "POST":
        return redirect(reverse("property_detail", args=[id]))

    name = (request.POST.get("name") or "").strip()
    mobile = (request.POST.get("mobile") or "").strip()
    message = (request.POST.get("message") or "").strip()
    consent = request.POST.get("consent")

    errors = []
    if not name:
        errors.append("Name is required.")
    if not mobile:
        errors.append("Mobile number is required.")
    if not consent:
        errors.append("Consent is required.")

    if errors:
        for e in errors:
            messages.error(request, e)
        return redirect(reverse("property_detail", args=[id]))

    Lead.objects.create(
        listing=listing,
        agent=listing.agent,
        full_name=name,
        phone=mobile,
        message=message or "",
    )

    messages.success(
        request,
        "Thank you. Your enquiry has been submitted successfully. The agent will contact you soon.",
    )
    return redirect(reverse("property_detail", args=[id]))



