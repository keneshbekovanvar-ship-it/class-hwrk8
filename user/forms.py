from django import forms
from users.models import CustomUser
from django.contrib.authforms import UserCreationForm

GENDER = (
     ('MALE', 'MALE')
    ('FEMALE', 'FEMALE')
)

email = forms.EmailField(required=True)
photo = forms.ImageField(required=True)
phone_number = forms.CharField(max_length=15, )