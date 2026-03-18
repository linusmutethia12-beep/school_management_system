from django.shortcuts import render, redirect
from .models import Invoice, Payment
from reportlab.pdfgen import canvas
from django.http import HttpResponse
from .models import Receipt
from django.db.models import Sum


def record_payment(request):

    form = PaymentForm()

    if request.method == "POST":

        form = PaymentForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect('payment_success')

    context = {
        'form':form
    }

    return render(request,'fees/payment_form.html',context)

def student_statement(request, student_id):

    invoices = Invoice.objects.filter(student_id=student_id)

    context = {

        "invoices": invoices

    }

    return render(request, "fees/student_statement.html", context)

def fees_dashboard(request):

    total_fees = Invoice.objects.aggregate(
        Sum('total_amount')
    )['total_amount__sum'] or 0


    total_paid = Payment.objects.aggregate(
        Sum('amount')
    )['amount__sum'] or 0


    balance = total_fees - total_paid


    today_payments = Payment.objects.filter(
        date_paid__date__exact=request.today if hasattr(request,'today') else None
    ).aggregate(Sum('amount'))['amount__sum'] or 0


    recent_payments = Payment.objects.order_by(
        '-date_paid'
    )[:10]


    invoices = Invoice.objects.all()

    defaulters = []

    for invoice in invoices:

        if invoice.balance() > 0:

            defaulters.append(invoice)


    context = {

        "total_fees": total_fees,
        "total_paid": total_paid,
        "balance": balance,
        "today_payments": today_payments,
        "recent_payments": recent_payments,
        "defaulters": defaulters[:10]

    }

    return render(request,"fees/dashboard.html",context)
def print_receipt(request, receipt_id):

    receipt = Receipt.objects.get(id=receipt_id)

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'inline; filename="receipt.pdf"'

    p = canvas.Canvas(response)

    p.drawString(100,800,"School Fee Receipt")

    p.drawString(100,770,f"Receipt Number: {receipt.receipt_number}")

    p.drawString(100,750,f"Student: {receipt.payment.invoice.student}")

    p.drawString(100,730,f"Amount: {receipt.payment.amount}")

    p.drawString(100,710,f"Method: {receipt.payment.method}")

    p.drawString(100,690,f"Date: {receipt.payment.date_paid}")

    p.showPage()

    p.save()

    return response