from django.urls import path
from . import views

urlpatterns = [
    path('add/', views.add_hospital, name='add_hospital'),
    path('list/', views.hospital_list, name='hospital_list'),
    path('update/<int:id>/', views.update_hospital, name='update_hospital'),
    path('delete/<int:id>/', views.delete_hospital, name='delete_hospital'),
    path('department/add/', views.add_department, name='add_department'),
    path('department/list/', views.department_list, name='department_list'),
    path('department/update/<int:id>/', views.update_department, name='update_department'),
    path('department/delete/<int:id>/', views.delete_department, name='delete_department'),
]