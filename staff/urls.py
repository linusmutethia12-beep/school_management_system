from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.staff_dashboard, name='staff_dashboard'),
    path('list/', views.staff_list, name='staff_list'),
    path('add/', views.staff_create, name='staff_create'),
    path('edit/<int:pk>/', views.staff_update, name='staff_update'),
    path('delete/<int:pk>/', views.staff_delete, name='staff_delete'),
]