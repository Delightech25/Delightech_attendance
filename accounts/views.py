from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login,logout
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from employees.models import Employee
from attendance.models import Attendance
from payroll.models import Payroll
from attendance.utils import mark_attendance
from datetime import date
from datetime import date, timedelta
from payroll.models import Payroll


def login_view(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            if user.is_superuser:
                 return redirect('admin_dashboard')

            return redirect('dashboard')
        else:

            return HttpResponse(
                "Invalid Credentials"
            )

    return render(request, 'login.html')


@login_required
def dashboard(request):
    employee = Employee.objects.filter(

        user=request.user

    ).first()

    today_attendance = None

    if employee:

        today_attendance = Attendance.objects.filter(

            employee=employee,

            date=date.today()

        ).first()

    context = {

        'employee': employee,

        'attendance': today_attendance
    }


    return render(
        request,
        'dashboard.html',
        context
    )
    
@login_required
def attendance_page(request):

    employee = Employee.objects.filter(
        user=request.user
    ).first()

    if request.method == 'POST':

        return redirect('face-webcam')

    else:

        message = None

    attendance_records = Attendance.objects.filter(
        employee=employee
    ).order_by('-date')

    context = {

        'attendance_records': attendance_records,

        'message': message,
    }

    return render(
        request,
        'attendance.html',
        context
    )
@login_required
def payroll_page(request):

    employee = Employee.objects.filter(
        user=request.user
    ).first()

    payroll_records = Payroll.objects.filter(
        employee=employee
    )

    context = {

        'payroll_records': payroll_records,
    }

    return render(
        request,
        'payroll.html',
        context
    )
    
@login_required
def logout_view(request):

    logout(request)

    return redirect('login')


@login_required
def attendance_history(request):

    payroll_summary = []

    if request.user.is_superuser:

        attendance_records = Attendance.objects.select_related(
            'employee'
        ).all()

        total_days = attendance_records.count()

        present_days = attendance_records.filter(
            status='Present'
        ).count()

        late_days = attendance_records.filter(
            status='Late'
        ).count()

        employees = Employee.objects.all()

        for emp in employees:

            present = Attendance.objects.filter(
                employee=emp,
                status='Present'
            ).count()

            late = Attendance.objects.filter(
                employee=emp,
                status='Late'
            ).count()

            absent = Attendance.objects.filter(
                employee=emp,
                status='Absent'
            ).count()

            per_day_salary = float(emp.salary) / 30

            deductible_days = max(
                absent - 2,
                0
            )

            deduction = deductible_days * per_day_salary

            final_salary = float(emp.salary) - deduction

            payroll_summary.append({
                'employee': emp,
                'present': present,
                'late': late,
                'absent': absent,
                'deduction': round(deduction, 2),
                'final_salary': round(final_salary, 2),
            })

    else:

        employee = Employee.objects.filter(
            user=request.user
        ).first()

        attendance_records = Attendance.objects.filter(
            employee=employee
        )

        total_days = attendance_records.count()

        present_days = attendance_records.filter(
            status='Present'
        ).count()

        late_days = attendance_records.filter(
            status='Late'
        ).count()

    filter_type = request.GET.get('filter')

    today = date.today()

    if filter_type == 'today':

        attendance_records = attendance_records.filter(
            date=today
        )

    elif filter_type == 'week':

        week_start = today - timedelta(days=7)

        attendance_records = attendance_records.filter(
            date__gte=week_start
        )

    elif filter_type == 'month':

        attendance_records = attendance_records.filter(
            date__month=today.month,
            date__year=today.year
        )

    attendance_records = attendance_records.order_by(
        '-date'
    )

    attendance_percentage = 0

    if total_days > 0:

        attendance_percentage = round(
            (present_days / total_days) * 100,
            2
        )

    return render(
        request,
        'attendance_history.html',
        {
            'attendance_records': attendance_records,
            'total_days': total_days,
            'present_days': present_days,
            'late_days': late_days,
            'attendance_percentage': attendance_percentage,
            'is_admin': request.user.is_superuser,
            'payroll_summary': payroll_summary,
        }
    )


@login_required
def admin_dashboard(request):

    employees = Employee.objects.all()

    total_employees = employees.count()

    present_today = Attendance.objects.filter(
        status='Present',
        date=date.today()
    ).count()

    late_today = Attendance.objects.filter(
        status='Late',
        date=date.today()
    ).count()

    attendance_count = Attendance.objects.count()

    return render(
        request,
        'admin_dashboard.html',
        {
            'employees': employees,
            'total_employees': total_employees,
            'present_today': present_today,
            'late_today': late_today,
            'attendance_count': attendance_count,
        }
    )
    
    
@login_required
def edit_employee(request, employee_id):

    employee = Employee.objects.get(
        id=employee_id
    )

    if request.method == 'POST':

        employee.first_name = request.POST.get(
            'first_name'
        )

        employee.last_name = request.POST.get(
            'last_name'
        )

        employee.email = request.POST.get(
            'email'
        )

        employee.phone = request.POST.get(
            'phone'
        )

        employee.department = request.POST.get(
            'department'
        )

        employee.designation = request.POST.get(
            'designation'
        )

        employee.save()

        return redirect(
            'admin_dashboard'
        )

    return render(
        request,
        'edit_employee.html',
        {
            'employee': employee
        }
    )

@login_required
def delete_employee(request, employee_id):

    employee = Employee.objects.get(
        id=employee_id
    )

    employee.delete()

    return redirect(
        'admin_dashboard'
    )