from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
# from django.contrib.auth



class Accountcreationform(UserCreationForm):
    
    email = forms.EmailField()
    
    role = forms.ChoiceField(
        
        choices=[
            ('doctor','Doctor'),
            ('patient','Patient'),
            ] 
        )
    class meta:
        model = User
        fields = ['username','email','role',]