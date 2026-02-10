from rest_framework.generics import ListAPIView
from lms.models import LMSLoanAccount
from lms.serializers import LMSLoanAccountListSerializer


class LMSLoanAccountListAPIView(ListAPIView):
    queryset = LMSLoanAccount.objects.select_related("customer")
    serializer_class = LMSLoanAccountListSerializer
