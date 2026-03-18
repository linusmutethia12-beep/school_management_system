from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.db.models import Sum, Avg
from django.template.loader import render_to_string
from weasyprint import HTML
import pandas as pd
import matplotlib.pyplot as plt
import io
import base64

from .forms import MarksForm
from .models import Mark, ExamTimetable, Subject
from students.models import Student
from .sms import send_result_sms
from .comments import generate_comment
from django.contrib.auth.decorators import login_required, permission_required

@permission_required('exams.view_exam', raise_exception=True)
def exam_dashboard(request):
    exams=ExamTimetable.objects.all()
    return render(request, 'exams/dashboard.html', {'exams': exams})

# -------------------------
# Enter marks & send SMS
# -------------------------
def enter_marks(request):
    if request.method == 'POST':
        form = MarksForm(request.POST)
        if form.is_valid():
            mark = form.save()
            # Send SMS to parent
            phone = mark.student.phone_number
            message = f"Hello! {mark.student.name} scored {mark.score} in {mark.subject.name}."
            send_sms(phone, message)
            return redirect('enter_marks')
    else:
        form = MarksForm()
    return render(request, 'exams/enter_marks.html', {'form': form})


# -------------------------
# Class results ranking
# -------------------------
def class_results(request, exam_id):
    results = (
        Mark.objects
        .filter(exam_id=exam_id)
        .values('student__name')
        .annotate(total=Sum('score'))
        .order_by('-total')
    )
    return render(request, 'exams/class_results.html', {'results': results})


# -------------------------
# Individual student results
# -------------------------
def student_results(request):
    student = request.user.student
    marks = Mark.objects.filter(student=student)
    
    # Generate performance graph
    subjects = [m.subject.name for m in marks]
    scores = [m.score for m in marks]
    fig, ax = plt.subplots()
    ax.bar(subjects, scores, color='skyblue')
    ax.set_title(f"{student.name} Performance")
    ax.set_ylabel('Score')
    ax.set_ylim(0, 100)
    plt.xticks(rotation=45)
    
    buffer = io.BytesIO()
    plt.tight_layout()
    plt.savefig(buffer, format='png')
    buffer.seek(0)
    graph_image = base64.b64encode(buffer.getvalue()).decode()
    buffer.close()
    
    return render(request, 'exams/student_results.html', {
        'marks': marks,
        'graph_image': graph_image
    })


# -------------------------
# Parent portal results
# -------------------------
def parent_results(request):
    student = request.user.student
    marks = Mark.objects.filter(student=student)
    return render(request, 'parents/results.html', {'marks': marks})


# -------------------------
# Exam timetable
# -------------------------
def timetable(request):
    exams = ExamTimetable.objects.all()
    return render(request, 'exams/timetable.html', {'exams': exams})


# -------------------------
# Upload marks via Excel
# -------------------------
def upload_marks(request):
    if request.method == 'POST' and request.FILES.get('file'):
        df = pd.read_excel(request.FILES['file'])
        for row in df.itertuples():
            mark = Mark.objects.create(
                student_id=row.student_id,
                subject_id=row.subject_id,
                exam_id=row.exam_id,
                score=row.score
            )
            # Send SMS automatically
            phone = mark.student.phone_number
            message = f"Hello! {mark.student.name} scored {mark.score} in {mark.subject.name}."
            send_sms(phone, message)
    return redirect('enter_marks')


# -------------------------
# Generate individual report card PDF
# -------------------------
def report_card(request, student_id):
    student = Student.objects.get(id=student_id)
    marks = Mark.objects.filter(student=student)
    
    total = sum([m.score for m in marks])
    comment = generate_comment(total)
    
    # Performance graph
    subjects = [m.subject.name for m in marks]
    scores = [m.score for m in marks]
    fig, ax = plt.subplots()
    ax.bar(subjects, scores, color='lightgreen')
    ax.set_title(f"{student.name} Performance")
    ax.set_ylabel('Score')
    ax.set_ylim(0, 100)
    plt.xticks(rotation=45)
    
    buffer = io.BytesIO()
    plt.tight_layout()
    plt.savefig(buffer, format='png')
    buffer.seek(0)
    graph_image = base64.b64encode(buffer.getvalue()).decode()
    buffer.close()
    
    html = render_to_string('exams/report_card.html', {
        'student': student,
        'marks': marks,
        'total': total,
        'comment': comment,
        'graph_image': graph_image
    })
    
    pdf = HTML(string=html).write_pdf()
    return HttpResponse(pdf, content_type='application/pdf')


# -------------------------
# Generate class reports
# -------------------------
def generate_class_reports(request):
    students = Student.objects.all()
    return render(request, 'exams/class_reports.html', {'students': students})