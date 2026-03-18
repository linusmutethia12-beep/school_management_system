import uuid
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Payment, Receipt


@receiver(post_save, sender=Payment)
def create_receipt(sender, instance, created, **kwargs):

    if created:

        Receipt.objects.create(

            payment=instance,

            receipt_number="RCPT-" + str(uuid.uuid4())[:8]

        )