from django.urls import path

from api import views

urlpatterns = [
    path("health", views.health),
    path("tickets", views.submit_ticket),
    path("escalations", views.list_escalations),
]
