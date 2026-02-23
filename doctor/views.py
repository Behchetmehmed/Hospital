from django.shortcuts import render

# Create your views here.
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from doctor.models import Doctor
from doctor.forms import DoctorForm


class DoctorListView(ListView):
    model = Doctor
    template_name = "doctor/doctor-list.html"
    context_object_name = "doctors"
    paginate_by = 5


class DoctorDetailView(DetailView):
    model = Doctor
    template_name = "doctor/doctor-details.html"
    context_object_name = "doctor"


class DoctorCreateView(CreateView):
    model = Doctor
    form_class = DoctorForm
    template_name = "doctor/doctor-create.html"
    success_url = reverse_lazy("doctor-list")


class DoctorUpdateView(UpdateView):
    model = Doctor
    form_class = DoctorForm
    template_name = "doctor/doctor-edit.html"
    success_url = reverse_lazy("doctor-list")


class DoctorDeleteView(DeleteView):
    model = Doctor
    template_name = "doctor/doctor-delete.html"
    success_url = reverse_lazy("doctor-list")