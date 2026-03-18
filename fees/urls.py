from django.urls import path
from . import views

urlpatterns = [

    path('payment/', views.record_payment, name="record_payment"),
    path('receipt/<int:receipt_id>/', views.print_receipt, name='print_receipt'),
    path('dashboard/', views.fees_dashboard, name='fees_dashboard'),

]