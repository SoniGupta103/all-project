from django.db import models
from los.models import LoanApplication, BankDetail

class Mandate(models.Model):
    STATUS_CHOICES = (
        ('PENDING', 'Pending'),
        ('SUCCESS', 'Success'),
        ('FAILED', 'Failed'),
    )

    loan_application = models.OneToOneField(
        LoanApplication,
        on_delete=models.CASCADE,
        related_name="mandate",
        null=True,
        blank=True
    )
    bank = models.OneToOneField(
        BankDetail,
        on_delete=models.CASCADE,
        related_name="mandate",
        null=True,
        blank=True
    )

    penny_drop_status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='PENDING'
    )

    enach_status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='PENDING'
    )

    action = models.CharField(  
        max_length=10,
        choices=STATUS_CHOICES,
        default='PENDING'
    )

    failure_reason = models.TextField(blank=True, null=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        loan_id = getattr(self.loan_application, 'id', 'None')
        return f"Mandate - {loan_id}"

    # Optional helper to get bank name
    @property
    def bank_name(self):
        if self.bank:
            return getattr(self.bank, "name", str(self.bank))
        return "-"
