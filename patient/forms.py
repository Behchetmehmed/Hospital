from django import forms
from django.core.exceptions import ValidationError

from patient.models import Patient


class PatientBaseForm(forms.ModelForm):
    class Meta:
        model = Patient
        exclude = ("created_at",)
        labels = {
            "first_name": "First Name",
            "last_name": "Last Name",
            "age": "Age",
            "email": "Email Address",
            "phone_number": "Phone Number",
            "medical_history": "Medical History",
        }
        help_texts = {
            "medical_history": "Optional: add past medical conditions.",
        }
        widgets = {
            "first_name": forms.TextInput(attrs={"placeholder": "John"}),
            "last_name": forms.TextInput(attrs={"placeholder": "Doe"}),
            "age": forms.NumberInput(attrs={"placeholder": "30"}),
            "email": forms.EmailInput(attrs={"placeholder": "john@example.com"}),
            "phone_number": forms.TextInput(attrs={"placeholder": "+359888123456"}),
            "medical_history": forms.Textarea(attrs={"rows": 3}),
        }

    def clean_age(self):
        age = self.cleaned_data.get("age")
        if age is not None and age > 120:
            raise ValidationError("Age seems unrealistic.")
        return age


class PatientCreateForm(PatientBaseForm):
    pass


class PatientEditForm(PatientBaseForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["email"].disabled = True


class PatientDeleteForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = ()

    def save(self, commit=True):
        if commit:
            self.instance.delete()
        return self.instance