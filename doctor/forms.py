from django import forms

from doctor.models import Doctor


class DoctorForm(forms.ModelForm):
    class Meta:
        model = Doctor
        fields = "__all__"
        labels = {
            "first_name": "First Name",
            "last_name": "Last Name",
            "specialization": "Specialization",
            "years_of_experience": "Years of Experience",
            "departments": "Departments",
        }
        widgets = {
            "first_name": forms.TextInput(attrs={"placeholder": "Anna"}),
            "last_name": forms.TextInput(attrs={"placeholder": "Ivanova"}),
            "years_of_experience": forms.NumberInput(attrs={"min": 0}),
            "departments": forms.CheckboxSelectMultiple(),
        }

    def clean_years_of_experience(self):
        years = self.cleaned_data.get("years_of_experience")
        if years is not None and years > 80:
            raise forms.ValidationError("Experience value is too high.")
        return years