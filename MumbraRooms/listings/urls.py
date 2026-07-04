from django.urls import path

from listings import views

urlpatterns = [
    path('properties/', views.properties, name='properties'),
    path('', views.my_listings, name='my_listings'),
    path('add/', views.add_listing, name='add_listing'),
    path('property/<int:id>/', views.property_detail, name='property_detail'),
    path('property/<int:id>/enquiry/', views.property_enquiry, name='property_enquiry'),
    path('<int:pk>/edit/', views.edit_listing, name='edit_listing'),
    path('<int:pk>/delete/', views.delete_listing, name='delete_listing'),
    path('<int:pk>/image/<int:image_id>/delete/', views.delete_listing_image, name='delete_listing_image'),
]






