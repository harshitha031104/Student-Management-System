from django.shortcuts import render,redirect
from .forms import StudentForm
from .models import Student
from django.contrib import messages
# Create your views here.

def home(request):
    return render(request, "home.html")

def add_student(request):
    if request.method == "POST":
        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Student added successfully!")
            return redirect("student_list")

    else:
        form = StudentForm()

    return render(request, "add_student.html", {"form": form})


def student_list(request):
    search = request.GET.get("search")

    if search:
        students = Student.objects.filter(name__icontains=search)
    else:
        students = Student.objects.all()
    return render(request, "student_list.html", {"students": students})


def edit_student(request, id):
    student = Student.objects.get(id=id)

    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)

        if form.is_valid():
            form.save()
            messages.success(request, "Student updated successfully!")
            return redirect("student_list")
    else:
        form = StudentForm(instance=student)

    return render(request, "edit_student.html", {"form": form})


def delete_student(request, id):
    student = Student.objects.get(id=id)
    if request.method == "POST":
        student.delete()
        messages.success(request, "Student deleted successfully!")
        return redirect("student_list")

    return render(request, "delete_student.html", {"student": student})