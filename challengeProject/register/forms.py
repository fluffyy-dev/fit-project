from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.db import models
from django.utils import timezone


class RegisterForm(UserCreationForm):
    email = forms.EmailField()

    # accRegDdate = forms.DateTimeField(default=timezone.now)
    # compsCompleted = forms.IntegerField()
    # compsWon = forms.IntegerField()

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]