from django import forms
from django.utils import timezone

from appointments.models import Appointment


class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        exclude = ("is_completed",)
        widgets = {
            "appointment_date": forms.DateTimeInput(attrs={"type": "datetime-local"}),
            "notes": forms.Textarea(attrs={"rows": 3}),
        }

    def clean_appointment_date(self):
        date = self.cleaned_data.get("appointment_date")
        if date and date < timezone.now():
            raise forms.ValidationError("Appointment date must be in the future.")
        return date