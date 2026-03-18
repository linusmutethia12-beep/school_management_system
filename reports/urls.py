from django.urls import path
from . import views

urlpatterns = [
    # Student
    path('student/', views.student_report, name='student_report'),
    path('student/excel/', views.export_student_excel, name='student_report_excel'),
    path('student/pdf/', views.export_student_pdf, name='student_report_pdf'),

    # Staff
    path('staff/', views.staff_report, name='staff_report'),
    path('staff/excel/', views.export_staff_excel, name='staff_report_excel'),
    path('staff/pdf/', views.export_staff_pdf, name='staff_report_pdf'),

    # Finance
    path('finance/', views.finance_report, name='finance_report'),
    path('finance/excel/', views.export_finance_excel, name='finance_report_excel'),
    path('finance/pdf/', views.export_finance_pdf, name='finance_report_pdf'),

    path('dashboard/', views.reports_dashboard, name='reports_dashboard'),
]