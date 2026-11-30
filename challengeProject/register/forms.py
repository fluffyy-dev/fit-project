from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.db import models
from django.utils import timezone


class RegisterForm(UserCreationForm):
    email = forms.EmailField()

    # accRegDdate = forms.DateTimeField(default=timezone.now)
    display_name = forms.CharField()
    # compsCompleted = forms.IntegerField()
    # compsWon = forms.IntegerField()

    class Meta:
        model = User
        fields = ["username", "display_name", "email", "password1", "password2"]

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.RESTRICT)
    compsCompleted = models.IntegerField(default=0)
    compsWon = models.IntegerField(default=0)
    accRegDdate = models.DateTimeField(default=timezone.now)