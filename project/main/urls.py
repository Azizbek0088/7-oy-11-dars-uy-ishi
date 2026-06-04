from django.urls import path
from .views import (home, student_detail, student_by_course, student_create, student_update,
                    course_create, course_update, register_view, login_view, logout_view)


urlpatterns = [
    path('', home, name='home'),

    path('student/create/', student_create, name='student_create'),
    path('student/update/<int:student_id>/', student_update, name='student_update'),

    path('course/create/', course_create, name='course_create'),
    path('course/update/<int:course_id>/', course_update, name='course_update'),


    path('register/', register_view, name='register_view'),
    path('login/', login_view, name='login_view'),
    path('logout/', logout_view, name='logout_view'),

    path('course/<int:course_id>/',student_by_course, name='student_by_course'),
    path('student/<int:student_id>/',student_detail, name='student_detail'),
]