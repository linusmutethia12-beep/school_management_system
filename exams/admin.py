from django.contrib import admin
from .models import ExamTimetable, Mark, Subject

# Register your models here
admin.site.register(ExamTimetable)
admin.site.register(Subject)

@admin.register(Mark)
class MarkAdmin(admin.ModelAdmin):
    list_display = ('student', 'subject', 'exam', 'score')
    list_filter = ('exam', 'subject')
    search_fields = ('student__name', 'subject__name')