from django.shortcuts import render
from django.http import HttpResponse
from django.template.loader import render_to_string
import pandas as pd
from weasyprint import HTML

from students.models import Student
from staff.models import Staff
from fees.models import Payment

# -----------------------------
# STUDENT REPORT
# -----------------------------
def student_report(request):
    students = Student.objects.all()
    return render(request, 'reports/student_report.html', {'students': students})

def export_student_excel(request):
    students = Student.objects.all()
    data = [{'Name': s.name, 'Class': s.student_class.name, 'Email': s.email, 'Phone': s.phone} for s in students]
    df = pd.DataFrame(data)
    response = HttpResponse(content_type='application/vnd.ms-excel')
    response['Content-Disposition'] = 'attachment; filename="student_report.xlsx"'
    df.to_excel(response, index=False)
    return response

def export_student_pdf(request):
    students = Student.objects.all()
    html_string = render_to_string('reports/student_report_pdf.html', {'students': students})
    pdf = HTML(string=html_string).write_pdf()
    response = HttpResponse(pdf, content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="student_report.pdf"'
    return response

# -----------------------------
# STAFF REPORT
# -----------------------------
def staff_report(request):
    staff_members = Staff.objects.all()
    return render(request, 'reports/staff_report.html', {'staff_members': staff_members})

def export_staff_excel(request):
    staff_members = Staff.objects.all()
    data = [{'Name': s.name, 'Position': s.position, 'Email': s.email, 'Phone': s.phone} for s in staff_members]
    df = pd.DataFrame(data)
    response = HttpResponse(content_type='application/vnd.ms-excel')
    response['Content-Disposition'] = 'attachment; filename="staff_report.xlsx"'
    df.to_excel(response, index=False)
    return response

def export_staff_pdf(request):
    staff_members = Staff.objects.all()
    html_string = render_to_string('reports/staff_report_pdf.html', {'staff_members': staff_members})
    pdf = HTML(string=html_string).write_pdf()
    response = HttpResponse(pdf, content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="staff_report.pdf"'
    return response

# -----------------------------
# FINANCE REPORT
# -----------------------------
def finance_report(request):
    payments = Payment.objects.all()
    return render(request, 'reports/finance_report.html', {'payments': payments})

def export_finance_excel(request):
    payments = Payment.objects.all()
    data = [{'Student': p.student.name, 'Type': p.payment_type, 'Amount': p.amount,
             'Date': p.date_paid, 'Status': p.status} for p in payments]
    df = pd.DataFrame(data)
    response = HttpResponse(content_type='application/vnd.ms-excel')
    response['Content-Disposition'] = 'attachment; filename="finance_report.xlsx"'
    df.to_excel(response, index=False)
    return response

def export_finance_pdf(request):
    payments = Payment.objects.all()
    html_string = render_to_string('reports/finance_report_pdf.html', {'payments': payments})
    pdf = HTML(string=html_string).write_pdf()
    response = HttpResponse(pdf, content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="finance_report.pdf"'
    return response

def reports_dashboard(request):
    students = Student.objects.all()
    staff_members = Staff.objects.all()
    payments = Payment.objects.all()

    context = {
        'students': students,
        'staff_members': staff_members,
        'payments': payments,
    }
    return render(request, 'reports/dashboard.html', context)