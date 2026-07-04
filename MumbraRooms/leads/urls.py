from django.urls import path

from leads import views

urlpatterns = [
    path('lead/<int:pk>/', views.lead_detail, name='lead_detail'),
]

