from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

from .models import Student
from .forms import StudentForm


# Home Page

def home(request):
    return render(request, 'home.html')


# About Page

def about(request):
    return render(request, 'about.html')


# Contact Page

def contact(request):
    return render(request, 'contact.html')


# Register Page

def register(request):

    if request.method == 'POST':

        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        user.save()

        return redirect('login')

    return render(request, 'register.html')


# Login Page

def user_login(request):

    if request.method == 'POST':

        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect('dashboard')

    return render(request, 'login.html')


# Logout

def user_logout(request):

    logout(request)

    return redirect('login')


# Dashboard

@login_required

def dashboard(request):

    total_students = Student.objects.count()

    return render(request, 'dashboard.html', {
        'total_students': total_students
    })


# Student List

@login_required

def student_list(request):

    search = request.GET.get('search')

    if search:
        students = Student.objects.filter(name__icontains=search)
    else:
        students = Student.objects.all()

    return render(request, 'student_list.html', {
        'students': students
    })


# Add Student

@login_required

def add_student(request):

    form = StudentForm()

    if request.method == 'POST':

        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('student_list')

    return render(request, 'add_student.html', {
        'form': form
    })


# Update Student

@login_required

def update_student(request, id):

    student = Student.objects.get(id=id)

    form = StudentForm(instance=student)

    if request.method == 'POST':

        form = StudentForm(request.POST, instance=student)

        if form.is_valid():
            form.save()
            return redirect('student_list')

    return render(request, 'update_student.html', {
        'form': form
    })


# Delete Student

@login_required

def delete_student(request, id):

    student = Student.objects.get(id=id)

    student.delete()

    return redirect('student_list')
