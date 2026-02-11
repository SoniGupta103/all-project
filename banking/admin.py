from django.contrib import admin
from .models import Mandate

@admin.register(Mandate)
class MandateAdmin(admin.ModelAdmin):
    list_display = (
        "application_id",
        "customer_name",
        "bank_name",           # Use property from model
        "penny_drop_status",
        "enach_status",
        "action",
    )


    list_select_related = ("loan_application", "loan_application__customer", "bank")

    # -------------------------
    # Custom display fields
    # -------------------------
    @admin.display(description="Application ID")
    def application_id(self, obj):
        return getattr(obj.loan_application, "id", None)

    @admin.display(description="Customer")
    def customer_name(self, obj):
        customer = getattr(obj.loan_application, "customer", None)
        if not customer:
            return "-"
        return (
            getattr(customer, "full_name", None)
            or getattr(customer, "name", None)
            or getattr(customer, "applicant_name", None)
            or f"{getattr(customer, 'first_name', '')} {getattr(customer, 'last_name', '')}".strip()
        )

    @admin.display(description="Bank")
    def bank_name(self, obj):
        bank = getattr(obj, "bank", None)
        if not bank:
            return "-"
        return getattr(bank, "name", str(bank))
