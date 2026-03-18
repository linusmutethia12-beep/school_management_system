import africastalking
from django.conf import settings
from .models import SMSLog

africastalking.initialize(settings.AFRICASTALKING_USERNAME, settings.AFRICASTALKING_API_KEY)
sms = africastalking.SMS

def send_sms(phone, message):
    try:
        response = sms.send(message, [phone])
        SMSLog.objects.create(phone_number=phone, message=message, status="Sent")
        print("SMS sent:", response)
        return True
    except Exception as e:
        SMSLog.objects.create(phone_number=phone, message=message, status="Failed")
        print("SMS failed:", str(e))
        return False

def send_bulk_sms(users, message):
    for user in users:
        if hasattr(user, 'phone_number'):
            send_sms(user.phone_number, message)