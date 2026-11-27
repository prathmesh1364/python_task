
from django.db import models
from django.contrib.auth.models import User
from hospitals.models import Hospital
from doctors.models import Doctor


class Patient(models.Model):

    GENDER_CHOICES = [
        ('male', 'Male'),
        ('female', 'Female'),
        ('other', 'Other'),
    ]

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='patient_record'
    )

    full_name = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)

    date_of_birth = models.DateField()

    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES
    )

    address = models.TextField()


    hospital = models.ForeignKey(
        Hospital,
        on_delete=models.CASCADE,
        related_name='patients'
    )

    doctors = models.ManyToManyField(
        Doctor,
        related_name='patients',
        blank=True
    )

    def __str__(self):
        return self.full_name
