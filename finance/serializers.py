from rest_framework import serializers
from .models import (
    ManageFinancialYear,
    ManageAssessmentYear,
    ManageReportingPeriod,
    ManageHoliday,
    ManageWorkingDay,
    ManageWorkingHour,
    ManageOvertime,
)


class FinancialYearSerializer(serializers.ModelSerializer):
    class Meta:
        model = ManageFinancialYear
        fields = "__all__"
        read_only_fields = ("name",)


class AssessmentYearSerializer(serializers.ModelSerializer):
    class Meta:
        model = ManageAssessmentYear
        fields = "__all__"
        read_only_fields = ("name", "start_date", "end_date")


class ReportingPeriodSerializer(serializers.ModelSerializer):
    class Meta:
        model = ManageReportingPeriod
        fields = "__all__"


class HolidaySerializer(serializers.ModelSerializer):
    class Meta:
        model = ManageHoliday
        fields = "__all__"


class WorkingDaySerializer(serializers.ModelSerializer):
    class Meta:
        model = ManageWorkingDay
        fields = "__all__"


class WorkingHourSerializer(serializers.ModelSerializer):
    class Meta:
        model = ManageWorkingHour
        fields = "__all__"


class OvertimeSerializer(serializers.ModelSerializer):
    class Meta:
        model = ManageOvertime
        fields = "__all__"
