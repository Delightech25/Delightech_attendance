from attendance.models import Attendance
from .models import Payroll


def generate_payroll(employee, month, basic_salary):

    present_days = Attendance.objects.filter(
        employee=employee,
        status='Present'
    ).count()

    absent_days = 30 - present_days

    per_day_salary = basic_salary / 30

    deductions = absent_days * per_day_salary

    final_salary = basic_salary - deductions

    payroll = Payroll.objects.create(
        employee=employee,
        month=month,
        present_days=present_days,
        absent_days=absent_days,
        basic_salary=basic_salary,
        deductions=deductions,
        final_salary=final_salary
    )

    return payroll
