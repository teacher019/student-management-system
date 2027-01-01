from django.contrib import admin
from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "email",
        "phone_number",
        "age",
        "department",
    )

    search_fields = (
        "name",
        "email",
        "phone_number",
        "department",
    )

    list_filter = (
        "department",
        "age",
    )

    ordering = ("name",)
    list_per_page = 20
