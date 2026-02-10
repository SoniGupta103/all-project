from rest_framework.generics import ListAPIView
from .models import LoanAccount
from .serializers import LoanAccountListSerializer


class LoanAccountListAPIView(ListAPIView):
    queryset = LoanAccount.objects.all()
    serializer_class = LoanAccountListSerializer
