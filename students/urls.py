from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='home'),
    path('', views.student_list, name='student_list'),
    path('classes/', views.class_list, name='class_list'),

    # Dashboard
    path('dashboard/', views.dashboard, name='dashboard'),

    # Class URLs
    path('classes/add/', views.class_add, name='class_add'),
    path('classes/<int:pk>/edit/', views.class_edit, name='class_edit'),
    path('classes/<int:pk>/delete/', views.class_delete, name='class_delete'),

    # Subject URLs
    path('subjects/', views.subject_list, name='subject_list'),
    path('subjects/add/', views.subject_add, name='subject_add'),
    path('subjects/<int:pk>/edit/', views.subject_edit, name='subject_edit'),
    path('subjects/<int:pk>/delete/', views.subject_delete, name='subject_delete'),
]