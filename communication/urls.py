from django.urls import path
from . import views

urlpatterns = [
    path('send/', views.send_message, name='send_sms'),
    path('send/bulk/', views.send_bulk_message, name='send_bulk_sms'),
    path('dashboard/', views.sms_dashboard, name='sms_dashboard'),
]