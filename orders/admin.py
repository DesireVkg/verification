from django.contrib import admin
from .models import Order

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display  = ("reference", "type_recharge", "email", "amount", "currency", "status", "created_at")
    list_filter   = ("status", "type_recharge", "currency", "country")
    search_fields = ("reference", "email", "code1")
    readonly_fields = ("reference", "created_at", "updated_at")
    list_editable = ("status",)
