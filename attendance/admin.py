from django.contrib import admin
from .models import Attendance, AttendanceSession


class AttendanceAdmin(admin.ModelAdmin):
    list_display = ('student', 'session', 'status')
    list_filter = ('status', 'session')


admin.site.register(Attendance)
admin.site.register(AttendanceSession)