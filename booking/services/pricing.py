from decimal import Decimal


def calculate_booking_price(service, distance_km, home_size, floor_count, has_elevator, slot):
    """
    Calculates estimated moving price based on business rules.

    Formula:
    base service price
    + distance fee
    + home size multiplier
    + floor fee
    + weekend surcharge
    """

    base_price = Decimal(service.base_price)
    distance_fee = Decimal(distance_km) * Decimal("2.50")

    home_size_multiplier = {
        "Studio": Decimal("1.00"),
        "1 Bedroom": Decimal("1.15"),
        "2 Bedroom": Decimal("1.30"),
        "3 Bedroom": Decimal("1.50"),
        "4+ Bedroom": Decimal("1.80"),
        "Office": Decimal("2.00"),
    }.get(home_size, Decimal("1.00"))

    floor_fee = Decimal("0.00")
    if not has_elevator:
        floor_fee = Decimal(floor_count) * Decimal("25.00")

    subtotal = (base_price + distance_fee + floor_fee) * home_size_multiplier

    weekend_surcharge = Decimal("0.00")
    if slot.date.weekday() in [5, 6]:
        weekend_surcharge = subtotal * Decimal("0.20")

    total = subtotal + weekend_surcharge

    return total.quantize(Decimal("0.01"))