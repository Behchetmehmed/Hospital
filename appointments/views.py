from django.shortcuts import render

# Create your views here.
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from appointments.models import Appointment
from appointments.forms import AppointmentForm


class AppointmentListView(ListView):
    model = Appointment
    template_name = "appointments/appointment-list.html"
    context_object_name = "appointments"
    paginate_by = 5


class AppointmentDetailView(DetailView):
    model = Appointment
    template_name = "appointments/appointment-details.html"
    context_object_name = "appointment"


class AppointmentCreateView(CreateView):
    model = Appointment
    form_class = AppointmentForm
    template_name = "appointments/appointment-create.html"
    success_url = reverse_lazy("appointment-list")


class AppointmentUpdateView(UpdateView):
    model = Appointment
    form_class = AppointmentForm
    template_name = "appointments/appointment-edit.html"
    success_url = reverse_lazy("appointment-list")


class AppointmentDeleteView(DeleteView):
    model = Appointment
    template_name = "appointments/appointment-delete.html"
    success_url = reverse_lazy("appointment-list")