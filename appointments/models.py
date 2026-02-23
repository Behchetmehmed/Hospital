from django.core.exceptions import ValidationError
from django.db import models
from django.utils import timezone

from patient.models import Patient
from doctor.models import Doctor, Department


class Appointment(models.Model):
    NOTES_MAX_LENGTH = 500

    patient = models.ForeignKey(
        Patient,
        on_delete=models.CASCADE,
        related_name="appointments",
    )
    doctor = models.ForeignKey(
        Doctor,
        on_delete=models.CASCADE,
        related_name="appointments",
    )
    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE,
        related_name="appointments",
    )
    appointment_date = models.DateTimeField(
        verbose_name="Appointment Date",
    )
    notes = models.TextField(
        max_length=NOTES_MAX_LENGTH,
        blank=True,
    )
    is_completed = models.BooleanField(default=False)

    class Meta:
        ordering = ["-appointment_date"]

    def clean(self):
        if self.appointment_date and self.appointment_date < timezone.now():
            raise ValidationError(
                {"appointment_date": "Appointment date must be in the future."}
            )

    def __str__(self):
        return f"Appointment: {self.patient} with {self.doctor}"


