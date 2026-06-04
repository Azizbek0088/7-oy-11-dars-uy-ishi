from django import forms
from .models import Student, Course
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User
class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = '__all__'

class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = '__all__'



class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('username','password1', 'password2')

class LoginForm(AuthenticationForm):
    model = User
    fields = ('username', 'password')