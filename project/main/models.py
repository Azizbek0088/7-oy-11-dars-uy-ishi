from django.db import models

class Course(models.Model):
    name = models.CharField(max_length=255, verbose_name='Nomi')
    price = models.CharField(max_length=255, verbose_name='Narxi')

    def __str__(self):
        return self.name


class Student(models.Model):
    name = models.CharField(max_length=255, verbose_name='Ismi')
    age = models.PositiveIntegerField(verbose_name='Yoshi')
    phone = models.IntegerField(verbose_name='Raqami')
    address = models.CharField(max_length=255, verbose_name='Yashash joyi')

    course = models.ForeignKey(Course, on_delete=models.CASCADE)


    def __str__(self):
        return f" Ismi: {self.name}  Yoshi: {self.age} Kurs: {self.course}"

