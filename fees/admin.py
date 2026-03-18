from django.contrib import admin
from .models import *
from .services.invoice_generator import generate_class_invoices
from .models import FeeStructure
from .services.term_invoice_generator import generate_term_invoices


@admin.action(description="Generate invoices for this term")
def generate_term_fees(modeladmin, request, queryset):

    for structure in queryset:

        count = generate_term_invoices(
            structure.term,
            structure.academic_year
        )

        modeladmin.message_user(
            request,
            f"{count} invoices generated for {structure.term}"
        )

@admin.action(description="Generate invoices for this structure")
def generate_invoices(modeladmin, request, queryset):

    for structure in queryset:

        count = generate_class_invoices(structure)

        modeladmin.message_user(
            request,
            f"{count} invoices created for {structure}"
        )

@admin.register(FeeCategory)
class FeeCategoryAdmin(admin.ModelAdmin):
    list_display = ['name']


@admin.register(FeeStructure)
class FeeStructureAdmin(admin.ModelAdmin):
    list_display = ['class_name','term','academic_year']
    actions = [generate_term_fees]


@admin.register(FeeItem)
class FeeItemAdmin(admin.ModelAdmin):
    list_display = ['structure','category','amount']


@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = ['student','structure','total_amount','due_date']


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ['invoice','amount','method','reference','date_paid']


@admin.register(Receipt)
class ReceiptAdmin(admin.ModelAdmin):
    list_display = ['receipt_number','created_at']
