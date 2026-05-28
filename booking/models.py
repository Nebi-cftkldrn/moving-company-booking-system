from django.db import models

# Create your models here.
from django.conf import settings
from django.db import models
from django.utils import timezone


class MovingService(models.Model):
    name = models.CharField(max_length=120)
    description = models.TextField()
    base_price = models.DecimalField(max_digits=10, decimal_places=2)
    estimated_duration_hours = models.PositiveIntegerField(default=2)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class AvailabilitySlot(models.Model):
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    max_capacity = models.PositiveIntegerField(default=3)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["date", "start_time"]

    def __str__(self):
        return f"{self.date} {self.start_time}-{self.end_time}"


class Booking(models.Model):
    class Status(models.TextChoices):
        PENDING = "PENDING", "Pending"
        CONFIRMED = "CONFIRMED", "Confirmed"
        PAID = "PAID", "Paid"
        CANCELLED = "CANCELLED", "Cancelled"
        COMPLETED = "COMPLETED", "Completed"

    customer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="bookings"
    )

    service = models.ForeignKey(MovingService, on_delete=models.PROTECT)
    slot = models.ForeignKey(AvailabilitySlot, on_delete=models.PROTECT)

    pickup_address = models.TextField()
    dropoff_address = models.TextField()

    distance_km = models.DecimalField(max_digits=6, decimal_places=2)

    home_size = models.CharField(max_length=50)
    floor_count = models.PositiveIntegerField(default=0)
    has_elevator = models.BooleanField(default=False)

    estimated_price = models.DecimalField(max_digits=10, decimal_places=2)

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING
    )

    notes = models.TextField(blank=True)

    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Booking #{self.id} - {self.customer.username}"


class Payment(models.Model):
    class Status(models.TextChoices):
        PENDING = "PENDING", "Pending"
        SUCCESS = "SUCCESS", "Success"
        FAILED = "FAILED", "Failed"

    booking = models.OneToOneField(
        Booking,
        on_delete=models.CASCADE,
        related_name="payment"
    )

    amount = models.DecimalField(max_digits=10, decimal_places=2)

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING
    )

    transaction_id = models.CharField(max_length=100, blank=True)
    payment_method = models.CharField(max_length=50, default="TEST_CARD")

    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"Payment for Booking #{self.booking.id}"


class NotificationLog(models.Model):
    class Channel(models.TextChoices):
        EMAIL = "EMAIL", "Email"
        SMS = "SMS", "SMS"

    booking = models.ForeignKey(
        Booking,
        on_delete=models.CASCADE,
        related_name="notifications"
    )

    channel = models.CharField(max_length=10, choices=Channel.choices)
    recipient = models.CharField(max_length=120)
    message = models.TextField()
    is_sent = models.BooleanField(default=True)

    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.channel} notification for Booking #{self.booking.id}"