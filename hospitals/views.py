
from django.shortcuts import render, redirect, get_object_or_404
from .models import Hospital,Department
from .forms import HospitalForm,DepartmentForm


def add_hospital(request):

    if request.method == 'POST':

        form = HospitalForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect('hospital_list')

    else:
        form = HospitalForm()

    return render(request, 'add_hospital.html', {'form': form})


def hospital_list(request):

    hospitals = Hospital.objects.all()

    return render(
        request,
        'hospital_list.html',
        {'hospitals': hospitals}
    )


def update_hospital(request, id):

    hospital = get_object_or_404(Hospital, id=id)

    if request.method == 'POST':

        form = HospitalForm(request.POST, request.FILES, instance=hospital)

        if form.is_valid():
            form.save()
            return redirect('hospital_list')

    else:
        form = HospitalForm(instance=hospital)

    return render(
        request,
        'add_hospital.html',
        {'form': form}
    )


def delete_hospital(request, id):

    hospital = get_object_or_404(Hospital, id=id)

    if request.method == 'POST':
        hospital.delete()
        return redirect('hospital_list')

    return render(
        request,
        'delete_hospital.html',
        {'hospital': hospital}
    )



def add_department(request):
    
    if request.method == 'POST':

        form = DepartmentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('department_list')

    else:
        form = DepartmentForm()

    return render(request, 'add_department.html', {'form': form})


def department_list(request):

    departments = Department.objects.select_related('hospital').all()

    return render(
        request,
        'department_list.html',
        {'departments': departments}
    )


def update_department(request, id):

    department = get_object_or_404(Department, id=id)

    if request.method == 'POST':

        form = DepartmentForm(request.POST, instance=department)

        if form.is_valid():
            form.save()
            return redirect('department_list')

    else:
        form = DepartmentForm(instance=department)

    return render(request, 'add_department.html', {'form': form})


def delete_department(request, id):

    department = get_object_or_404(Department, id=id)

    if request.method == 'POST':
        department.delete()
        return redirect('department_list')

    return render(
        request,
        'delete_department.html',
        {'department': department}
    )