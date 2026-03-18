from students.models import Student
from fees.models import FeeStructure, Invoice


def generate_class_invoices(structure):

    students = Student.objects.filter(
        class_name=structure.class_name
    )

    total = sum(item.amount for item in structure.items.all())

    invoices_created = 0

    for student in students:

        invoice, created = Invoice.objects.get_or_create(
            student=student,
            structure=structure,
            defaults={
                "total_amount": total
            }
        )

        if created:
            invoices_created += 1

    return invoices_created