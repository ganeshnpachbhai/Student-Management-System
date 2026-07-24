from django.shortcuts import render,redirect
from app.forms import AddStudentForm
from app.models import Student
from django.contrib import messages
# Create your views here.
def home(request):
    student_count = Student.objects.count()
    course_count = Student.objects.values('course').distinct().count()
    context = {
        'student_count': student_count,
        'course_count': course_count,
    }
    return render(request, 'app/home.html', context)     

def add_student(request):
    if request.method == 'POST':
        form = AddStudentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student added successfully!')
            form = AddStudentForm()
    else:
        form = AddStudentForm()

    context = {
        'form': form,
    }
    return render(request, 'app/add_student.html', context)

def list_students(request):
    students = Student.objects.all()
    context = {
        'students': students,
    }
    return render(request, 'app/list.html', context)

def update(request, id):
    student = Student.objects.get(id=id)
    if request.method == 'POST':
        form = AddStudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student updated successfully!')
        return redirect('list')
    else:
        form = AddStudentForm(instance=student)

    context = {
        'form': form,
    }
    return render(request, 'app/update.html', context)

def detail(request, id):
    student = Student.objects.get(id=id)
    context = {
        'student': student,
    }
    return render(request, 'app/detail.html', context)


def delete_student(request, id):
    student = Student.objects.get(id=id)
    if request.method == 'POST':
        student.delete()
        return redirect('list')

    context = {
        'student': student,
    }
    return render(request, 'app/delete.html', context)