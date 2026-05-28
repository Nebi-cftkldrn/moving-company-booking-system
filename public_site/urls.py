from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("services/", views.services, name="services"),
    path("service-areas/", views.service_areas, name="service_areas"),
    path("crew/", views.crew, name="crew"),
    path("contact/", views.contact, name="contact"),
]