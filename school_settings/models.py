from django.db import models

class SchoolSettings(models.Model):
    school_name = models.CharField(max_length=200)
    school_logo = models.ImageField(upload_to='school_logo/', blank=True, null=True)
    school_address = models.TextField()
    phone_number = models.CharField(max_length=20)
    email = models.EmailField()
    academic_year = models.CharField(max_length=20)
    school_motto = models.CharField(max_length=200)
    term_or_semester = models.CharField(max_length=50)

    def __str__(self):
        return self.school_name
