import csv
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib import messages

from .forms import BookingForm
from .models import Payment
from .services.pricing import calculate_booking_price
from .services.availability import validate_booking_slot
from .services.notifications import send_booking_notifications


@login_required
def create_booking(request):
    if request.method == "POST":
        form = BookingForm(request.POST)

        if form.is_valid():
            booking = form.save(commit=False)
            booking.customer = request.user

            try:
                validate_booking_slot(booking.slot)

                estimated_price = calculate_booking_price(
                    service=booking.service,
                    distance_km=booking.distance_km,
                    home_size=booking.home_size,
                    floor_count=booking.floor_count,
                    has_elevator=booking.has_elevator,
                    slot=booking.slot,
                )

                booking.estimated_price = estimated_price
                booking.status = booking.Status.CONFIRMED
                booking.save()

                Payment.objects.create(
                    booking=booking,
                    amount=estimated_price,
                    status=Payment.Status.SUCCESS,
                    transaction_id=f"TEST-{booking.id}",
                )

                send_booking_notifications(booking)

                messages.success(request, "Booking created successfully.")
                return redirect("/booking/dashboard/")

            except ValueError as e:
                messages.error(request, str(e))

    else:
        form = BookingForm()

    return render(request, "booking/create_booking.html", {"form": form})


@login_required
def customer_dashboard(request):
    bookings = request.user.bookings.all().order_by("-created_at")

    return render(
        request,
        "booking/customer_dashboard.html",
        {"bookings": bookings}
    )


@login_required
def cancel_booking(request, booking_id):
    booking = request.user.bookings.get(id=booking_id)

    if booking.status in [
        booking.Status.PENDING,
        booking.Status.CONFIRMED,
        booking.Status.PAID,
    ]:
        booking.status = booking.Status.CANCELLED
        booking.save()
        messages.success(request, "Booking cancelled successfully.")

    return redirect("/booking/dashboard/")


@login_required
def export_bookings_csv(request):
    if not request.user.is_staff:
        messages.error(request, "You are not authorized to export bookings.")
        return redirect("/booking/dashboard/")

    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = 'attachment; filename="bookings_export.csv"'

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

    from .models import Booking

    bookings = Booking.objects.all().order_by("-created_at")

    for booking in bookings:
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
@login_required
def booking_detail(request, booking_id):
    booking = request.user.bookings.get(id=booking_id)

    payment = Payment.objects.filter(booking=booking).first()

    notifications = booking.notifications.all()

    return render(
        request,
        "booking/booking_detail.html",
        {
            "booking": booking,
            "payment": payment,
            "notifications": notifications,
        },
    )