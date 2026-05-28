from django.urls import path
from . import views

urlpatterns = [
    path("create/", views.create_booking, name="create_booking"),
    path("dashboard/", views.customer_dashboard, name="customer_dashboard"),
    path("cancel/<int:booking_id>/", views.cancel_booking, name="cancel_booking"),
    path("export/csv/", views.export_bookings_csv, name="export_bookings_csv"),
    path("<int:booking_id>/", views.booking_detail, name="booking_detail"),
]