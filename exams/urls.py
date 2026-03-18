from django.urls import path
from . import views

urlpatterns = [

    path('results/', views.student_results, name='student_results'),
    path('parent-results/', views.parent_results, name='parent_results'),
    path('timetable/', views.timetable, name='timetable'),
]