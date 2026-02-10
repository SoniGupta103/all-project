from django.contrib import admin
from .models import LoanAccount

@admin.register(LoanAccount)
class LoanAccountAdmin(admin.ModelAdmin):
    list_display = (
        "loan_account_number",
        "customer",
        "amount",
        "penny_drop_status",
        "enach_status",
        "created_at",
    )

    list_filter = (
        "penny_drop_status",
        "enach_status",
    )

    search_fields = (
        "loan_account_number",
        "customer__username",
    )
