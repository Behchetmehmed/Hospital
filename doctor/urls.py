from django.urls import path
from .views import (
    DoctorListView,
    DoctorDetailView,
    DoctorCreateView,
    DoctorUpdateView,
    DoctorDeleteView,
)

urlpatterns = [
    path("", DoctorListView.as_view(), name="doctor-list"),
    path("create/", DoctorCreateView.as_view(), name="doctor-create"),
    path("<int:pk>/", DoctorDetailView.as_view(), name="doctor-details"),
    path("<int:pk>/edit/", DoctorUpdateView.as_view(), name="doctor-edit"),
    path("<int:pk>/delete/", DoctorDeleteView.as_view(), name="doctor-delete"),
]