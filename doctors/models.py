
from django.db import models
from django.contrib.auth.models import User
from hospitals.models import Department


class Doctor(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='doctor_record'
    )

    full_name = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)

    qualification = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100)
    experience = models.PositiveIntegerField(default=0)


    departments = models.ManyToManyField(
        Department,
        related_name='doctors'
    )

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.full_name
