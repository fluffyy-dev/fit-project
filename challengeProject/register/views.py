from django.shortcuts import render, redirect
from .forms import RegisterForm #, Profile # Will add profiles if we have time

def register(response):
    if response.method == "POST":
        form = RegisterForm(response.POST)
        if form.is_valid():
            form.save()

            # profile = Profile()
            # # deafult profile stuff here
            # profile.save()

            return redirect("/")
    else:
        form = RegisterForm()

    return render(response, "register/register.html", {"form":form})