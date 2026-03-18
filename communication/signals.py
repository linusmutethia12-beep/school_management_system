from django.db.models.signals import post_save
from django.dispatch import receiver
from fees.models import Payment
from exams.models import ExamResult
from attendance.models import Attendance
from .sms import send_sms

@receiver(post_save, sender=Payment)
def send_fee_reminder(sender, instance, created, **kwargs):
    if created and instance.balance > 0:
        message = f"Dear Parent, {instance.student.name} has an outstanding fee of {instance.balance}."
        send_sms(instance.student.parent.phone_number, message)

@receiver(post_save, sender=ExamResult)
def send_exam_result(sender, instance, created, **kwargs):
    if created:
        message = f"Dear Parent, {instance.student.name} scored {instance.total_marks} marks."
        send_sms(instance.student.parent.phone_number, message)

@receiver(post_save, sender=Attendance)
def send_absent_alert(sender, instance, created, **kwargs):
    if created and instance.status == 'Absent':
        message = f"Alert: {instance.student.name} was absent today."
        send_sms(instance.student.parent.phone_number, message)