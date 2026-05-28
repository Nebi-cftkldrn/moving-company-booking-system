import csv
from django.contrib import admin
from django.http import HttpResponse

from .models import MovingService, AvailabilitySlot, Booking, Payment, NotificationLog


@admin.action(description="Export selected bookings to CSV")
def export_selected_bookings_csv(modeladmin, request, queryset):
    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = 'attachment; filename="selected_bookings_export.csv"'

    writer = csv.writer(response)
    writer.writerow([
        "Booking ID",
        "Customer",
        "Service",
        "Date",
        "Start Time",
        "Pickup Address",
        "Dropoff Address",
        "Distance KM",
        "Estimated Price",
        "Status",
        "Created At",
    ])

    for booking in queryset:
        writer.writerow([
            booking.id,
            booking.customer.username,
            booking.service.name,
            booking.slot.date,
            booking.slot.start_time,
            booking.pickup_address,
            booking.dropoff_address,
            booking.distance_km,
            booking.estimated_price,
            booking.status,
            booking.created_at,
        ])

    return response


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = [
        "id",
        "customer",
        "service",
        "slot",
        "estimated_price",
        "status",
        "created_at",
    ]
    list_filter = ["status", "service", "slot"]
    search_fields = ["customer__username", "pickup_address", "dropoff_address"]
    actions = [export_selected_bookings_csv]


admin.site.register(MovingService)
admin.site.register(AvailabilitySlot)
admin.site.register(Payment)
admin.site.register(NotificationLog)