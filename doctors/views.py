from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from .models import Doctor
from .forms import DoctorForm


def add_doctor(request):

    if request.method == 'POST':

        form = DoctorForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect('doctor_list')

    else:
        form = DoctorForm()

    return render(request, 'add_doctor.html', {'form': form})


def doctor_list(request):

    doctors = Doctor.objects.select_related(
        'user'
    ).prefetch_related(
        'departments'
    )

    return render(
        request,
        'doctor_list.html',
        {'doctors': doctors}
    )


def update_doctor(request, id):

    doctor = get_object_or_404(Doctor, id=id)

    if request.method == 'POST':

        form = DoctorForm(
            request.POST,
            request.FILES,
            instance=doctor
        )

        if form.is_valid():
            form.save()
            return redirect('doctor_list')

    else:
        form = DoctorForm(instance=doctor)

    return render(request, 'add_doctor.html', {'form': form})


def delete_doctor(request, id):

    doctor = get_object_or_404(Doctor, id=id)

    if request.method == 'POST':
        doctor.delete()
        return redirect('doctor_list')

    return render(
        request,
        'delete_doctor.html',
        {'doctor': doctor}
    )