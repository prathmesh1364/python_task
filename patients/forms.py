from django import forms
from .models import Patient


class PatientForm(forms.ModelForm):

    class Meta:
        model = Patient

        fields = [
            'user',
            'full_name',
            'email',
            'phone',
            'date_of_birth',
            'gender',
            'address',
            'hospital',
            'doctors'
        ]

        widgets = {
            'date_of_birth': forms.DateInput(
                attrs={'type': 'date'}
            ),
            'doctors': forms.CheckboxSelectMultiple()
        }