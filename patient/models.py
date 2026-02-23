from django.db import models

# Create your models here.
from django.core.validators import MinValueValidator, RegexValidator
from django.db import models


class Patient(models.Model):
    MAX_NAME_LENGTH = 50
    PHONE_REGEX = RegexValidator(
        regex=r'^\+?\d{7,15}$',
        message="Enter a valid phone number (7-15 digits, optional +)."
    )

    first_name = models.CharField(
        max_length=MAX_NAME_LENGTH,
        verbose_name="First Name",
    )
    last_name = models.CharField(
        max_length=MAX_NAME_LENGTH,
        verbose_name="Last Name",
    )
    age = models.PositiveIntegerField(
        validators=[MinValueValidator(0)],
        error_messages={
            "invalid": "Age must be a positive number.",
        },
    )
    email = models.EmailField(
        unique=True,
        verbose_name="Email Address",
    )
    phone_number = models.CharField(
        max_length=15,
        validators=[PHONE_REGEX],
        verbose_name="Phone Number",
    )
    medical_history = models.TextField(
        blank=True,
        verbose_name="Medical History",
        help_text="Optional field for past medical information.",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["last_name", "first_name"]
        verbose_name = "Patient"
        verbose_name_plural = "Patients"

    def __str__(self):
        return f"{self.first_name} {self.last_name}"