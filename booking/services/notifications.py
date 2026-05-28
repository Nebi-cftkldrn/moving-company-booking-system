from booking.models import NotificationLog


def send_booking_notifications(booking):
    """
    Simulates email and SMS booking confirmation.
    """

    email_message = (
        f"Booking #{booking.id} confirmed. "
        f"Estimated price: ${booking.estimated_price}"
    )

    sms_message = (
        f"Your moving booking #{booking.id} is confirmed."
    )

    NotificationLog.objects.create(
        booking=booking,
        channel=NotificationLog.Channel.EMAIL,
        recipient=booking.customer.email or booking.customer.username,
        message=email_message,
        is_sent=True,
    )

    NotificationLog.objects.create(
        booking=booking,
        channel=NotificationLog.Channel.SMS,
        recipient=booking.customer.phone_number or "N/A",
        message=sms_message,
        is_sent=True,
    )