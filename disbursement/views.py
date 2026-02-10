from rest_framework.generics import ListAPIView
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import LoanAccount
from .serializers import DisbursementQueueSerializer


# -------------------------------
# Disbursement Queue
# -------------------------------
class DisbursementQueueAPIView(ListAPIView):
    queryset = LoanAccount.objects.all()
    serializer_class = DisbursementQueueSerializer


# -------------------------------
# Disburse Loan (by application_id)
# -------------------------------
class DisburseLoanAPIView(APIView):
    def post(self, request, application_id):
        try:
            loan_account = LoanAccount.objects.get(
                loan_application__id=application_id
            )
        except LoanAccount.DoesNotExist:
            return Response(
                {"detail": "Loan account not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        loan_account.penny_drop_status = "SUCCESS"
        loan_account.enach_status = "SUCCESS"
        loan_account.save()

        return Response(
            {"detail": "Loan disbursed successfully"},
            status=status.HTTP_200_OK
        )
