from django.shortcuts import render, redirect
from .forms import MatchForm

# Create your views here.
# def create(response):
#     return render(response, "prematch/create.html")

def join(response):
    return render(response, "prematch/join.html")

def play(response):
    return render(response, "inmatch/play.html")


def createMatch(request):
    if request.method == "POST":

        form = MatchForm(request.POST)

        if form.is_valid():

            return redirect("/play")

    else:
        form = MatchForm()

    return render(request, "prematch/create.html", {"form": form})
