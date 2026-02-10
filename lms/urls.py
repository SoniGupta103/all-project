from django.urls import path
from .views import LMSLoanAccountListAPIView

urlpatterns = [
    path("", LMSLoanAccountListAPIView.as_view(), name="lms-loan-account-list"),
]
