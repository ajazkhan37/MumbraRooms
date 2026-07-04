from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import include, path

from mumbra_rooms.views import home

from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [

    path('admin/', admin.site.urls),

    # Auth
    path(
        'login/',
        __import__("mumbra_rooms.login_views").login_views.RoleBasedLoginView.as_view(
            template_name='registration/login.html'
        ),
        name='login'
    ),

    path('logout/', auth_views.LogoutView.as_view(), name='logout'),

    # Ensure login required redirects land on the correct login URL.
    # Django uses LOGIN_URL when handling @login_required for unauthorized users.
    path('accounts/', include('django.contrib.auth.urls')),


    # Public homepage
    path('', home, name='home'),

    # Agent area
    path('agent/', include('agents.urls')),

    # Listings (public property cards & detail)
    path('', include('listings.urls')),

    # Leads (agent dashboard links)
    path('', include('leads.urls')),

    # Public request to post property FREE
    path('post-property/', __import__("leads.views").views.post_property, name='post_property'),

]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


