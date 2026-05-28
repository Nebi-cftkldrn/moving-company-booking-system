from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import RegisterForm


def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            messages.success(request, f"Account created for {user.username}")
            return redirect("/accounts/login/")

    else:
        form = RegisterForm()

    return render(request, "accounts/register.html", {"form": form})