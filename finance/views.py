from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.core.exceptions import ValidationError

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
from .utils import yearly_view, half_yearly_view, quarterly_view, monthly_view


class FinancialYearViewSet(viewsets.ModelViewSet):
    queryset = ManageFinancialYear.objects.all()
    serializer_class = FinancialYearSerializer

    @action(detail=True, methods=["get"], url_path="view")
    def view_modes(self, request, pk=None):
        fy = self.get_object()
        mode = request.query_params.get("mode", "yearly")

        views = {
            "yearly": yearly_view,
            "half-yearly": half_yearly_view,
            "quarterly": quarterly_view,
            "monthly": monthly_view,
        }

        if mode not in views:
            return Response(
                {"error": "Invalid mode. Use yearly | half-yearly | quarterly | monthly"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        return Response({
            "financial_year": fy.name,
            "view_mode": mode,
            "periods": views[mode](fy),
        })


class AssessmentYearViewSet(viewsets.ModelViewSet):
    queryset = ManageAssessmentYear.objects.select_related("financial_year")
    serializer_class = AssessmentYearSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        try:
            instance = serializer.save()
        except ValidationError as e:
            return Response({"errors": e.message_dict}, status=status.HTTP_400_BAD_REQUEST)

        return Response(self.get_serializer(instance).data, status=status.HTTP_201_CREATED)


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
