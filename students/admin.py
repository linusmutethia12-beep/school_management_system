from django.contrib import admin
from .models import Student, SchoolClass, Subject

admin.site.register(Student)
@admin.register(SchoolClass)
class SchoolClassAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')

@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ('name', 'code')
    filter_horizontal = ('classes',)  