from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib import messages
from .models import Course, Student
from .forms import Student, CourseForm, StudentForm, RegisterForm, LoginForm


def home(request):
    courses = Course.objects.all()
    students = Student.objects.all()

    context = {
        'courses': courses,
        'students': students
    }
    return render(request, 'main/index.html',context)

def student_detail(request, student_id):
    student = get_object_or_404(Student, pk=student_id)

    context = {
        'student': student
    }
    return render(request, 'main/detail.html', context)

def student_by_course(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    students = Student.objects.filter(course=course)

    context = {
        'course': course,
        'students': students
    }

    return render(request, 'main/student_course.html', context)


def student_create(request):
    if request.method == 'POST':
        form = StudentForm(data=request.POST)
        if form.is_valid():
            student = form.save()
            return redirect('student_detail', student.id)
    else:
        form = StudentForm()
    context = {
        'form': form
    }
    return render(request, 'main/student_create.html', context)

def student_update(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    if request.method == 'POST':
        form = StudentForm(data=request.POST, files=request.FILES, instance=student)
        if form.is_valid():
            student = form.save()
            return redirect('student_detail', student.id)
    else:
        form = StudentForm(instance=student)

        context = {
            'form':form
        }
        return render(request, 'main/student_update.html', context)


def course_create(request):
    if request.method == 'POST':
        form = CourseForm(data=request.POST)
        if form.is_valid():
            course = form.save()
            return redirect('student_by_course', course_id=course.id)
    else:
        form = CourseForm()

    context = {
        'form': form
    }
    return render(request, 'main/student_create.html', context)

def course_update(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    if request.method == 'POST':
        form = CourseForm(data=request.POST, files=request.FILES, instance=course)
        if form.is_valid():
            course = form.save()
            return redirect('home')
    else:
        form = CourseForm(instance=course)

    context = {
        'form':form
    }
    return render(request, 'main/student_update.html', context)


def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(data=request.POST)
        if form.is_valid():
            user = form.save()
            login(request,user)
            messages.success(request, "Hisobga muvaffaqayatli kirildi ")
            return redirect('home')

    else:
        form = RegisterForm()
    context = {
        'form':form
    }
    return render(request, 'main/register.html', context)

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(
                request,f"Xush kelibsiz, {user.username}!")
            return redirect('home')
    else:
        form =  LoginForm()
    context = {
        'form':form
    }
    return render(request, 'main/register.html', context)

def logout_view(request):
    logout(request)
    messages.warning(request, "Tizimdan muvaffaqiyatli chiqdingiz")
    return redirect('home')
