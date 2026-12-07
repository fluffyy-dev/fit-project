from django.shortcuts import render


def index(response):
    return render(response, "main/home.html")

def settings(response):
    return render(response, "settings/settings.html")

def choose(response):
    return render(response, "play/choose.html")