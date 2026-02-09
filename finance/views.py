from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import (
    ManageFinancialYear,
    ManageAssessmentYear,
    ManageReportingPeriod,
    ManageHoliday,
    ManageWorkingDay,
    ManageWorkingHour,
    ManageOvertime,
)
from .serializers import (
    FinancialYearSerializer,
    AssessmentYearSerializer,
    ReportingPeriodSerializer,
    HolidaySerializer,
    WorkingDaySerializer,
    WorkingHourSerializer,
    OvertimeSerializer,
)
from .utils import (
    yearly_view,
    half_yearly_view,
    quarterly_view,
    monthly_view,
)


class FinancialYearViewSet(viewsets.ModelViewSet):
    queryset = ManageFinancialYear.objects.all()
    serializer_class = FinancialYearSerializer

    @action(detail=True, methods=["get"], url_path="view")
    def view_modes(self, request, pk=None):
        fy = self.get_object()
        mode = request.query_params.get("mode", "yearly")

        if mode == "yearly":
            periods = yearly_view(fy)
        elif mode == "half-yearly":
            periods = half_yearly_view(fy)
        elif mode == "quarterly":
            periods = quarterly_view(fy)
        elif mode == "monthly":
            periods = monthly_view(fy)
        else:
            return Response(
                {"error": "Invalid mode. Use yearly | half-yearly | quarterly | monthly"},
                status=400,
            )

        return Response({
            "financial_year": fy.name,
            "view_mode": mode,
            "periods": periods,
        })


class AssessmentYearViewSet(viewsets.ModelViewSet):
    queryset = ManageAssessmentYear.objects.select_related("financial_year")
    serializer_class = AssessmentYearSerializer


class ReportingPeriodViewSet(viewsets.ModelViewSet):
    queryset = ManageReportingPeriod.objects.all()
    serializer_class = ReportingPeriodSerializer


class HolidayViewSet(viewsets.ModelViewSet):
    queryset = ManageHoliday.objects.all()
    serializer_class = HolidaySerializer


class WorkingDayViewSet(viewsets.ModelViewSet):
    queryset = ManageWorkingDay.objects.all()
    serializer_class = WorkingDaySerializer


class WorkingHourViewSet(viewsets.ModelViewSet):
    queryset = ManageWorkingHour.objects.all()
    serializer_class = WorkingHourSerializer


class OvertimeViewSet(viewsets.ModelViewSet):
    queryset = ManageOvertime.objects.all()
    serializer_class = OvertimeSerializer
