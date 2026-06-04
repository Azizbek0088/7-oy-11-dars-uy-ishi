from django.contrib import admin
from .models import Student, Course

admin.site.site_title = "Strong Knowledge"
admin.site.site_header = "Strong Knowledge"


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('name', 'price')
    search_fields = ('name',)


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'age',
        'phone',
        'address',
        'course'
    )

    list_filter = (
        'course',
        'age'
    )

    search_fields = (
        'name',
        'phone',
        'address'
    )

    list_editable = (
        'age',
    )