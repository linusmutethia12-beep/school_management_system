from django.db import models
from students.models import Student


class FeeCategory(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
class FeeStructure(models.Model):

    class_name = models.CharField(max_length=50)
    term = models.CharField(max_length=20)
    academic_year = models.CharField(max_length=10)

    def __str__(self):
        return f"{self.class_name} - {self.term} - {self.academic_year}"
class FeeItem(models.Model):

    structure = models.ForeignKey(
        FeeStructure,
        on_delete=models.CASCADE,
        related_name="items"
    )

    category = models.ForeignKey(
        FeeCategory,
        on_delete=models.CASCADE
    )

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    def __str__(self):
        return f"{self.category} - {self.amount}"
class Invoice(models.Model):

    student = models.ForeignKey(
        'students.Student',
        on_delete=models.CASCADE
    )

    structure = models.ForeignKey(
        FeeStructure,
        on_delete=models.CASCADE
    )

    total_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    due_date = models.DateField()

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('student','structure')

    def total_paid(self):

        payments = self.payment_set.all()

        return sum(payment.amount for payment in payments)

    def balance(self):

        return self.total_amount - self.total_paid()

    def __str__(self):

        return f"{self.student} - {self.structure}"
class Payment(models.Model):

    METHOD_CHOICES = [
        ('cash','Cash'),
        ('mpesa','Mpesa'),
        ('bank','Bank'),
    ]

    invoice = models.ForeignKey(
        Invoice,
        on_delete=models.CASCADE
    )

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    method = models.CharField(
        max_length=20,
        choices=METHOD_CHOICES
    )

    reference = models.CharField(
        max_length=100,
        blank=True
    )

    date_paid = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.invoice.student} - {self.amount}"
class Receipt(models.Model):

    payment = models.OneToOneField(
        Payment,
        on_delete=models.CASCADE
    )

    receipt_number = models.CharField(
        max_length=50,
        unique=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.receipt_number
