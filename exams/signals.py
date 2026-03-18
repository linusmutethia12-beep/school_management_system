from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Result
from .sms import send_result_sms


@receiver(post_save, sender=Result)
def send_result_sms(sender, instance, created, **kwargs):
    if created:
        phone = instance.student.parent_phone

        message = (
            f"Hello, {instance.student.name} scored "
            f"{instance.marks} in {instance.subject}."
        )

        send_sms(phone, message)