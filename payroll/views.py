from django.shortcuts import render

# Create your views here.
from employees.models import Employee
from attendance.models import Attendance
from .models import Payroll
from datetime import datetime

def generate_payroll(request):

    current_month = datetime.now().strftime("%B %Y")

    employees = Employee.objects.all()

    for employee in employees:

        present_days = Attendance.objects.filter(
            employee=employee,
            status="Present"
        ).count()

        absent_days = Attendance.objects.filter(
            employee=employee,
            status="Absent"
        ).count()

        basic_salary = employee.salary

        deductions = (basic_salary / 30) * absent_days

        final_salary = basic_salary - deductions

        Payroll.objects.update_or_create(
            employee=employee,
            month=current_month,
            defaults={
                "present_days": present_days,
                "absent_days": absent_days,
                "basic_salary": basic_salary,
                "deductions": deductions,
                "final_salary": final_salary,
            }
        )

    payrolls = Payroll.objects.all()

    return render(
        request,
        "payroll.html",
        {"payrolls": payrolls}
    )