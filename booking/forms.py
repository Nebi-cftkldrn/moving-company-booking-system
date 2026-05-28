from django import forms
from .models import Booking


class BookingForm(forms.ModelForm):
    home_size = forms.ChoiceField(
        choices=[
            ("Studio", "Studio"),
            ("1 Bedroom", "1 Bedroom"),
            ("2 Bedroom", "2 Bedroom"),
            ("3 Bedroom", "3 Bedroom"),
            ("4+ Bedroom", "4+ Bedroom"),
            ("Office", "Office"),
        ]
    )

    class Meta:
        model = Booking
        fields = [
            "service",
            "slot",
            "pickup_address",
            "dropoff_address",
            "distance_km",
            "home_size",
            "floor_count",
            "has_elevator",
            "notes",
        ]

    def __init__(self, *args, **kwargs):
       super().__init__(*args, **kwargs)

       for field in self.fields.values():
         field.widget.attrs.update({
            "class": "form-control"
        })

       self.fields["has_elevator"].widget.attrs.update({
        "class": "form-check-input"
        })

       self.fields["pickup_address"].widget.attrs.update({
        "rows": 3
        })

       self.fields["dropoff_address"].widget.attrs.update({
        "rows": 3
       })

       self.fields["notes"].widget.attrs.update({
        "rows": 3
        })
       
       self.fields["slot"].label= "Select Moving Date & Time"