from django.contrib import admin

# Register your models here.
from .models import Employee


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):

    list_display = (
        'employee_id',
        'first_name',
        'last_name',
        'department',
        'designation',
        'salary',
        'is_active',
    )

    search_fields = (
        'employee_id',
        'first_name',
        'last_name',
        'department',
    )

    list_filter = (
        'department',
        'designation',
        'is_active',
    )