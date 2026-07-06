from django.shortcuts import render, redirect
from .models import Student

def home(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        university = request.POST.get("university")

        Student.objects.create(
            name=name,
            email=email,
            university=university
        )

        return redirect('/')

    return render(request, "index.html")
