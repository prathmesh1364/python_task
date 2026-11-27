from django import forms
from .models import Doctor


class DoctorForm(forms.ModelForm):

    class Meta:
        model = Doctor
        fields = [
            'user',
            'full_name',
            'email',
            'phone',
            'qualification',
            'specialization',
            'experience',
            'departments',
            'is_active'
        ]

        widgets = {
            'departments': forms.CheckboxSelectMultiple()
        }