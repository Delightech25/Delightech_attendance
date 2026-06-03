from django.shortcuts import render

# Create your views here.
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.contrib.auth.decorators import login_required
from .models import Employee
from .serializers import EmployeeSerializer
from django.shortcuts import  redirect
from django.contrib.auth.models import User
from .models import Employee

@api_view(['GET'])
def employee_list(request):

    employees = Employee.objects.all()

    serializer = EmployeeSerializer(
        employees,
        many=True
    )

    return Response(serializer.data)

def add_employee(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = User.objects.create_user(
            username=username,
            password=password
        )

        Employee.objects.create(

            user=user,

            employee_id=request.POST.get('employee_id'),

            first_name=request.POST.get('first_name'),

            last_name=request.POST.get('last_name'),

            email=request.POST.get('email'),

            phone=request.POST.get('phone'),

            department=request.POST.get('department'),

            designation=request.POST.get('designation'),

            salary=request.POST.get('salary'),

            joining_date=request.POST.get('joining_date'),
            
            profile_image=request.FILES.get('profile_image')

        )

        return redirect('admin_dashboard')

    return render(
        request,
        'add_employee.html'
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