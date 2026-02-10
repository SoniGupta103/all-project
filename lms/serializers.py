from rest_framework import serializers
from .models import LoanAccount


class LoanAccountListSerializer(serializers.ModelSerializer):
    loan_account_id = serializers.IntegerField(
        source="id",
        read_only=True
    )

    principal_amount = serializers.DecimalField(
        source="amount",
        max_digits=12,
        decimal_places=2,
        read_only=True
    )

    class Meta:
        model = LoanAccount
        fields = [
            "loan_account_id",
            "principal_amount",
            "penny_drop_status",
            "enach_status",
            "created_at",
        ]
