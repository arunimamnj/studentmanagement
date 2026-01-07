from django.shortcuts import render, redirect

# Create your views here.
from django.http import HttpResponse

from .models import Student


def home(request):
    return render(request, 'home.html')

def add_student(request):
    if request.method == "POST":
        Student.objects.create(
            name=request.POST['name'],
            age=request.POST['age'],
            course=request.POST['course'],
            email=request.POST['email']
        )
        return redirect('view')

    return render(request, 'add.html')

def view_student(request):
    student = Student.objects.all()
    return render(request, 'views.html',{'student':student})