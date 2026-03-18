from django.contrib import admin
from .models import Teacher

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ('user', 'subject', 'phone_number', 'date_joined')
    search_fields = ('user__first_name', 'user__last_name', 'subject')