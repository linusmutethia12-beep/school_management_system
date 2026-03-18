from django.db import models
from students.models import Student
from teacher.models import Teacher
from students.models import SchoolClass

class Subject(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=10)

    def __str__(self):
        return self.name


class Exam(models.Model):
    name = models.CharField(max_length=100)
    term = models.CharField(max_length=20)
    year = models.IntegerField()

    def __str__(self):
        return f"{self.name} - {self.term} {self.year}"


class ExamTimetable(models.Model):
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    exam_date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField(null=True, blank=True)
    def __str__(self):
        return f"{self.exam.name} - {self.subject}"


class Mark(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE)

    score = models.IntegerField()

    def __str__(self):
        return f"{self.student} {self.subject} {self.score}"
    

class Result(models.Model):
    student = models.CharField(max_length=100)
    subject = models.CharField(max_length=100)
    marks = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.student} - {self.subject}"    
