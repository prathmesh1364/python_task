from django.urls import path
from . import views

urlpatterns = [

    path('add/', views.add_patient, name='add_patient'),

    path('list/', views.patient_list, name='patient_list'),

    path('update/<int:id>/', views.update_patient, name='update_patient'),

    path('delete/<int:id>/', views.delete_patient, name='delete_patient'),

]