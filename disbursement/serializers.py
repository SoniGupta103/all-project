from rest_framework import serializers
from .models import LoanAccount

class DisbursementQueueSerializer(serializers.ModelSerializer):
    class Meta:
        model = LoanAccount
        fields = "__all__"
