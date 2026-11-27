from django.shortcuts import render, redirect, get_object_or_404
from .models import Patient
from .forms import PatientForm


def add_patient(request):

    if request.method == 'POST':

        form = PatientForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect('patient_list')

    else:
        form = PatientForm()

    return render(request, 'add_patient.html', {'form': form})


def patient_list(request):

    patients = Patient.objects.select_related(
        'user',
        'hospital'
    ).prefetch_related('doctors')

    return render(
        request,
        'patient_list.html',
        {'patients': patients}
    )


def update_patient(request, id):

    patient = get_object_or_404(Patient, id=id)

    if request.method == 'POST':

        form = PatientForm(
            request.POST,
            request.FILES,
            instance=patient
        )

        if form.is_valid():
            form.save()
            return redirect('patient_list')

    else:
        form = PatientForm(instance=patient)

    return render(request, 'add_patient.html', {'form': form})


def delete_patient(request, id):

    patient = get_object_or_404(Patient, id=id)

    if request.method == 'POST':
        patient.delete()
        return redirect('patient_list')

    return render(
        request,
        'delete_patient.html',
        {'patient': patient}
    )