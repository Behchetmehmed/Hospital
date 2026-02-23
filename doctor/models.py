from django.db import models

# Create your models here.
from django.core.validators import MinValueValidator
from django.db import models


class Department(models.Model):
    MAX_NAME_LENGTH = 100

    name = models.CharField(
        max_length=MAX_NAME_LENGTH,
        unique=True,
        verbose_name="Department Name",
    )
    floor = models.PositiveIntegerField(
        validators=[MinValueValidator(0)],
        verbose_name="Floor",
    )

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Doctor(models.Model):
    MAX_NAME_LENGTH = 50

    first_name = models.CharField(max_length=MAX_NAME_LENGTH)
    last_name = models.CharField(max_length=MAX_NAME_LENGTH)
    specialization = models.CharField(max_length=100)
    years_of_experience = models.PositiveIntegerField(
        validators=[MinValueValidator(0)]
    )

    departments = models.ManyToManyField(
        Department,
        related_name="doctors",
        verbose_name="Departments",
    )

    class Meta:
        ordering = ["last_name"]

    def __str__(self):
        return f"Dr. {self.first_name} {self.last_name}"