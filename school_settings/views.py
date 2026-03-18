from django.shortcuts import render
from .models import SchoolSettings

def dashboard(request):
    school = SchoolSettings.objects.first()
    return render(request, 'dashboard.html', {'school': school})
from django.shortcuts import render
from .models import SchoolSettings

def dashboard(request):
    school = SchoolSettings.objects.first()
    context = {'school': school} if school else {}
    return render(request, 'dashboard.html', context)
from django.shortcuts import render
from school_settings.models import SchoolSettings

# Safe imports with try/except
try:
    from students.models import Student
except ModuleNotFoundError:
    Student = None

try:
    from teachers.models import Teacher
except ModuleNotFoundError:
    Teacher = None

try:
    from classes.models import Class
except ModuleNotFoundError:
    Class = None

try:
    from fees.models import Invoice, Payment
except ModuleNotFoundError:
    Invoice = None
    Payment = None

def dashboard_view(request):
    # Get school settings (first record)
    school = SchoolSettings.objects.first()

    # Count students safely
    students_count = Student.objects.count() if Student else 0

    # Count teachers safely
    teachers_count = Teacher.objects.count() if Teacher else 0

    # Count classes safely
    classes_count = Class.objects.count() if Class else 0

    # Count pending fees safely
    if Fee:
        fees_due = Fee.objects.filter(status='pending').count()
    else:
        fees_due = 0

    context = {
        'school': school,
        'students_count': students_count,
        'teachers_count': teachers_count,
        'classes_count': classes_count,
        'fees_due': fees_due,
    }

    return render(request, 'dashboard.html', context)