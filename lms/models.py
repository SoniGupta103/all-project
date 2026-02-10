from django.db import models

from django.conf import settings


class LoanStatus(models.TextChoices):
    ACTIVE = "ACTIVE", "Active"
    CLOSED = "CLOSED", "Closed"


class ActionType(models.TextChoices):
    DEACTIVE = "DEACTIVE", "Deactive"
    TAKEN = "TAKEN", "Taken"


from django.db import models
from django.conf import settings

class LoanAccount(models.Model):
    loan_account_number = models.CharField(
        max_length=50,
        unique=True
    )

    customer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="loan_accounts"
    )

    amount = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    penny_drop_status = models.CharField(
        max_length=10,
        choices=[
            ("PENDING", "Pending"),
            ("SUCCESS", "Success"),
            ("FAILED", "Failed"),
        ],
        default="PENDING"
    )

    enach_status = models.CharField(
        max_length=10,
        choices=[
            ("PENDING", "Pending"),
            ("SUCCESS", "Success"),
            ("FAILED", "Failed"),
        ],
        default="PENDING"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.loan_account_number
