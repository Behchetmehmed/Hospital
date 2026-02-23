from django.urls import path
from .views import (
    AppointmentListView,
    AppointmentDetailView,
    AppointmentCreateView,
    AppointmentUpdateView,
    AppointmentDeleteView,
)

urlpatterns = [
    path("", AppointmentListView.as_view(), name="appointment-list"),
    path("create/", AppointmentCreateView.as_view(), name="appointment-create"),
    path("<int:pk>/", AppointmentDetailView.as_view(), name="appointment-details"),
    path("<int:pk>/edit/", AppointmentUpdateView.as_view(), name="appointment-edit"),
    path("<int:pk>/delete/", AppointmentDeleteView.as_view(), name="appointment-delete"),
]