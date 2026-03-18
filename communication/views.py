from django.shortcuts import render
from .sms import send_sms, send_bulk_sms
from .models import SMSLog, SMSTemplate, SMSRecipientGroup
from django.contrib.auth.decorators import login_required, permission_required

@login_required
@permission_required('communication.can_send_sms', raise_exception=True)
    
def send_message(request):
    if request.method == "POST":
        phone = request.POST.get("phone")
        message = request.POST.get("message")
        send_sms(phone, message)

    return render(request, "communication/send_sms.html")

def send_bulk_message(request):
    groups = SMSRecipientGroup.objects.all()
    templates = SMSTemplate.objects.all()

    if request.method == "POST":
        group_id = request.POST.get("group")
        template_id = request.POST.get("template")
        group = SMSRecipientGroup.objects.get(id=group_id)
        template = SMSTemplate.objects.get(id=template_id)
        send_bulk_sms(group.users.all(), template.content)

    return render(request, "communication/send_bulk_sms.html", {"groups": groups, "templates": templates})

def sms_dashboard(request):
    logs = SMSLog.objects.order_by('-sent_at')[:100]
    total_sent = SMSLog.objects.filter(status="Sent").count()
    total_failed = SMSLog.objects.filter(status="Failed").count()
    total_pending = SMSLog.objects.filter(status="Pending").count()
    
   # Data for chart
    chart_data = {
        'labels': ['Sent', 'Failed', 'Pending'],
        'counts': [total_sent, total_failed, total_pending]

    }

        # Handle bulk SMS form submission
    if request.method == "POST":
        template_id = request.POST.get("template")
        group_id = request.POST.get("group")
        if template_id and group_id:
            template = SMSTemplate.objects.get(id=template_id)
            group = SMSRecipientGroup.objects.get(id=group_id)
            send_bulk_sms(group.users.all(), template.content)
            return redirect('sms_dashboard')

    return render(request, "communication/dashboard.html", {
        "logs": logs,
        "templates": templates,
        "groups": groups,
        "chart_data": chart_data
    })