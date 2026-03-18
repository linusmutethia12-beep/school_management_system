from django.contrib import admin
from .models import Report
from django.http import HttpResponse
from django.template.loader import render_to_string
import pandas as pd
from weasyprint import HTML
from students.models import Student
from staff.models import Staff
from fees.models import Payment

@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = ('name', 'report_type', 'generated_by', 'created_at')
    list_filter = ('report_type', 'created_at')
    search_fields = ('name', 'generated_by__username')
    readonly_fields = ('created_at',)
    actions = [
        'export_student_excel', 'export_student_pdf',
        'export_staff_excel', 'export_staff_pdf',
        'export_finance_excel', 'export_finance_pdf'
    ]

    def save_model(self, request, obj, form, change):
        if not obj.generated_by:
            obj.generated_by = request.user
        super().save_model(request, obj, form, change)

    # ---------------- Student ----------------
    def export_student_excel(self, request, queryset):
        students = Student.objects.all()
        data = [{'Name': s.name, 'Class': s.student_class.name, 'Email': s.email, 'Phone': s.phone} for s in students]
        df = pd.DataFrame(data)
        response = HttpResponse(content_type='application/vnd.ms-excel')
        response['Content-Disposition'] = 'attachment; filename="student_report.xlsx"'
        df.to_excel(response, index=False)
        return response
    export_student_excel.short_description = "Export Student Excel"

    def export_student_pdf(self, request, queryset):
        students = Student.objects.all()
        html_string = render_to_string('reports/student_report_pdf.html', {'students': students})
        pdf = HTML(string=html_string).write_pdf()
        response = HttpResponse(pdf, content_type='application/pdf')
        response['Content-Disposition'] = 'attachment; filename="student_report.pdf"'
        return response
    export_student_pdf.short_description = "Export Student PDF"

    # ---------------- Staff ----------------
    def export_staff_excel(self, request, queryset):
        staff_members = Staff.objects.all()
        data = [{'Name': s.name, 'Position': s.position, 'Email': s.email, 'Phone': s.phone} for s in staff_members]
        df = pd.DataFrame(data)
        response = HttpResponse(content_type='application/vnd.ms-excel')
        response['Content-Disposition'] = 'attachment; filename="staff_report.xlsx"'
        df.to_excel(response, index=False)
        return response
    export_staff_excel.short_description = "Export Staff Excel"

    def export_staff_pdf(self, request, queryset):
        staff_members = Staff.objects.all()
        html_string = render_to_string('reports/staff_report_pdf.html', {'staff_members': staff_members})
        pdf = HTML(string=html_string).write_pdf()
        response = HttpResponse(pdf, content_type='application/pdf')
        response['Content-Disposition'] = 'attachment; filename="staff_report.pdf"'
        return response
    export_staff_pdf.short_description = "Export Staff PDF"

    # ---------------- Finance ----------------
    def export_finance_excel(self, request, queryset):
        payments = Payment.objects.all()
        data = [{'Student': p.student.name, 'Type': p.payment_type, 'Amount': p.amount,
                 'Date': p.date_paid, 'Status': p.status} for p in payments]
        df = pd.DataFrame(data)
        response = HttpResponse(content_type='application/vnd.ms-excel')
        response['Content-Disposition'] = 'attachment; filename="finance_report.xlsx"'
        df.to_excel(response, index=False)
        return response
    export_finance_excel.short_description = "Export Finance Excel"

    def export_finance_pdf(self, request, queryset):
        payments = Payment.objects.all()
        html_string = render_to_string('reports/finance_report_pdf.html', {'payments': payments})
        pdf = HTML(string=html_string).write_pdf()
        response = HttpResponse(pdf, content_type='application/pdf')
        response['Content-Disposition'] = 'attachment; filename="finance_report.pdf"'
        return response
    export_finance_pdf.short_description = "Export Finance PDF"