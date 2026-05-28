from booking.models import Booking


def get_confirmed_booking_count(slot):
    """
    Counts active bookings for a selected slot.
    Cancelled bookings are ignored.
    """

    return Booking.objects.filter(
        slot=slot
    ).exclude(
        status=Booking.Status.CANCELLED
    ).count()


def is_slot_available(slot):
    """
    Checks whether a slot still has available capacity.
    """

    if not slot.is_active:
        return False

    current_count = get_confirmed_booking_count(slot)
    return current_count < slot.max_capacity


def validate_booking_slot(slot):
    """
    Raises an error if the selected slot is not available.
    """

    if not is_slot_available(slot):
        raise ValueError("Selected slot is no longer available.")

    return True