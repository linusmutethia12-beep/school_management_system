from django.shortcuts import render, redirect, get_object_or_404
from .models import SchoolClass, Subject, Student, Teacher
from .forms import SchoolClassForm, SubjectForm

# ---------------- Dashboard ----------------
def dashboard(request):
    context = {
        'students_count': Student.objects.count(),
        'teachers_count': Teacher.objects.count(),
        'classes_count': SchoolClass.objects.count(),
        'subjects_count': Subject.objects.count(),
    }
    return render(request, 'students/dashboard.html', context)


# ---------------- Class Views ----------------
def class_add(request):
    return class_form_handler(request)

def class_edit(request, pk):
    return class_form_handler(request, pk)

def class_form_handler(request, pk=None):
    cls = get_object_or_404(SchoolClass, pk=pk) if pk else None
    form = SchoolClassForm(request.POST or None, instance=cls)
    if form.is_valid():
        form.save()
        return redirect('dashboard')
    return render(request, 'students/class_form.html', {'form': form})

def class_delete(request, pk):
    cls = get_object_or_404(SchoolClass, pk=pk)
    cls.delete()
    return redirect('dashboard')


# ---------------- Subject Views ----------------
def subject_add(request):
    return subject_form_handler(request)

def subject_edit(request, pk):
    return subject_form_handler(request, pk)

def subject_form_handler(request, pk=None):
    sub = get_object_or_404(Subject, pk=pk) if pk else None
    form = SubjectForm(request.POST or None, instance=sub)
    if form.is_valid():
        form.save()
        return redirect('dashboard')
    return render(request, 'students/subject_form.html', {'form': form})

def subject_delete(request, pk):
    sub = get_object_or_404(Subject, pk=pk)
    sub.delete()
    return redirect('dashboard')


# ---------------- List Subjects ----------------
def subject_list(request):
    subjects = Subject.objects.all()
    return render(request, 'students/subject_list.html', {'subjects': subjects})
from django.shortcuts import render
from .models import Student  # adjust if your model is named differently

def student_list(request):
    students = Student.objects.all()
    return render(request, 'students/student_list.html', {'students': students})

def class_list(request):
    classes = SchoolClass.objects.all()
    return render(request, 'students/class_list.html', {'classes': classes})