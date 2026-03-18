from students.models import Student
from fees.models import FeeStructure, Invoice


def generate_term_invoices(term, academic_year):

    structures = FeeStructure.objects.filter(
        term=term,
        academic_year=academic_year
    )

    invoices_created = 0

    for structure in structures:

        students = Student.objects.filter(
            class_name=structure.class_name
        )

        total_fee = sum(item.amount for item in structure.items.all())

        for student in students:

            invoice, created = Invoice.objects.get_or_create(
                student=student,
                structure=structure,
                defaults={
                    "total_amount": total_fee
                }
            )

            if created:
                invoices_created += 1

    return invoices_created