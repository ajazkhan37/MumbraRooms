from django.shortcuts import render

from listings.models import Listing


def home(request):
    active_listings = (
        Listing.objects.filter(status=Listing.STATUS_ACTIVE)
        .order_by('-updated_at', '-created_at')
        .all()
    )
    return render(request, 'home.html', {'active_listings': active_listings})



