# students/context_processors.py
from .models import SchoolSettings

def school_settings(request):
    try:
        settings = SchoolSettings.objects.latest('id')  # get the most recent entry
    except SchoolSettings.DoesNotExist:
        settings = None
    return {'school_settings': settings}