from django.shortcuts import render


def home(request):
    return render(request, "public_site/home.html")


def services(request):
    return render(request, "public_site/services.html")


def service_areas(request):
    return render(request, "public_site/service_areas.html")


def crew(request):
    return render(request, "public_site/crew.html")


def contact(request):
    return render(request, "public_site/contact.html")