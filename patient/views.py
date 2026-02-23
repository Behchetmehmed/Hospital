from django.shortcuts import render

# Create your views here.
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from patient.models import Patient
from patient.forms import (
    PatientCreateForm,
    PatientEditForm,
    PatientDeleteForm,
)


class PatientListView(ListView):
    model = Patient
    template_name = "patient/patient-list.html"
    context_object_name = "patients"
    paginate_by = 5


class PatientDetailView(DetailView):
    model = Patient
    template_name = "patient/patient-details.html"
    context_object_name = "patient"


class PatientCreateView(CreateView):
    model = Patient
    form_class = PatientCreateForm
    template_name = "patient/patient-create.html"
    success_url = reverse_lazy("patient-list")


class PatientUpdateView(UpdateView):
    model = Patient
    form_class = PatientEditForm
    template_name = "patient/patient-edit.html"
    success_url = reverse_lazy("patient-list")


class PatientDeleteView(DeleteView):
    model = Patient
    form_class = PatientDeleteForm
    template_name = "patient/patient-delete.html"
    success_url = reverse_lazy("patient-list")