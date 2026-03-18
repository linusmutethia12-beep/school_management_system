from django.shortcuts import render, redirect
from .models import Attendance, AttendanceSession
from students.models import Student
from datetime import date


def attendance_dashboard(request):
    total_students = Student.objects.count()
    present = Attendance.objects.filter(status='Present').count()
    absent = Attendance.objects.filter(status='Absent').count()

    context = {
        'total_students': total_students,
        'present': present,
        'absent': absent
    }

    return render(request, 'attendance/dashboard.html', context)


def take_attendance(request):

    students = Student.objects.all()

    if request.method == 'POST':

        session = AttendanceSession.objects.create(
            class_name=request.POST.get('class'),
            date=date.today()
        )

        for student in students:
            status = request.POST.get(f"student_{student.id}")

            Attendance.objects.create(
                session=session,
                student=student,
                status=status
            )

        return redirect('attendance_report')

    return render(request, 'attendance/take_attendance.html', {'students': students})


def attendance_report(request):

    records = Attendance.objects.select_related('student', 'session')

    return render(request, 'attendance/report.html', {'records': records})
