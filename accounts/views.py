from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from .forms import Accountcreationform
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .models import Profile
from hospitals.models import Hospital, Department
from doctors.models import Doctor
from patients.models import Patient
# Create your views here.
def create_account(request):
        if request.method == "POST":
            
            form = Accountcreationform(request.POST)
            
            if form.is_valid():
                
                user = form.save()
                
                profile, created = Profile.objects.get_or_create(
                user=user
                )
                
                profile.role = form.cleaned_data['role']
                
                messages.success(request,'Account created successfully!')
                return redirect('login')
        else:
            form = Accountcreationform()
        
        return render( request,'create_account.html',{'form':form} )
    




def login_view(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            
            role = user.profile.role
            
            if role == 'admin':
                return redirect('admin_dashboard')
            
            elif role == 'patient':
                return redirect('pationt_dashbord')
            
            elif role == 'doctor':
                return redirect("doctor_dashboard")

        else:
            messages.error(request, 'Invalid username or password')

    return render(request, 'registration/login.html')


def logout_view(request):

    if request.method == 'POST':
        logout(request)
        return redirect('login')

    return redirect('dashboard')






def dashboard(request):

    total_hospitals = Hospital.objects.count()
    total_departments = Department.objects.count()
    total_doctors = Doctor.objects.count()
    total_patients = Patient.objects.count()

    context = {
        'total_hospitals': total_hospitals,
        'total_departments': total_departments,
        'total_doctors': total_doctors,
        'total_patients': total_patients,
    }

    return render(request, 'dashboard.html', context)







@login_required
def admin_dashboard(request):
    return render(request, 'admin_dashboard.html')


@login_required
def doctor_dashboard(request):
    return render(request, 'doctor_dashboard.html')


@login_required
def patient_dashboard(request):
    return render(request, 'patient_dashboard.html')                              