from django.urls import path
from .views import (
    PatientListView,
    PatientDetailView,
    PatientCreateView,
    PatientUpdateView,
    PatientDeleteView,
)

urlpatterns = [
    path("", PatientListView.as_view(), name="patient-list"),
    path("create/", PatientCreateView.as_view(), name="patient-create"),
    path("<int:pk>/", PatientDetailView.as_view(), name="patient-details"),
    path("<int:pk>/edit/", PatientUpdateView.as_view(), name="patient-edit"),
    path("<int:pk>/delete/", PatientDeleteView.as_view(), name="patient-delete"),
]