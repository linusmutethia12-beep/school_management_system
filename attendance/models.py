from django.db import models
from students.models import Student
from teacher.models import Teacher


class AttendanceSession(models.Model):
    class_name = models.CharField(max_length=100)
    date = models.DateField()
    teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return f"{self.class_name} - {self.date}"


class Attendance(models.Model):

    STATUS = (
        ('Present', 'Present'),
        ('Absent', 'Absent'),
        ('Late', 'Late'),
        ('Excused', 'Excused'),
    )

    session = models.ForeignKey(AttendanceSession, on_delete=models.CASCADE)
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    status = models.CharField(max_length=10, choices=STATUS)

    def __str__(self):
        return f"{self.student} - {self.status}"
# Create your models here.
