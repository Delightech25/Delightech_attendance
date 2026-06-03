from django.shortcuts import render

from rest_framework.decorators import api_view
from rest_framework.response import Response

from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from employees.models import Employee
from datetime import date
from datetime import datetime

from .models import Attendance
from .models import FaceAttendance
from geopy.distance import geodesic

from .serializers import (
    AttendanceSerializer,
    FaceAttendanceSerializer
)

from .face_verify import verify_employee_face
OFFICE_LOCATION = (

    17.50982517519004, 78.47699402206446
)

@api_view(['POST'])
def face_attendance(request):

    

    serializer = FaceAttendanceSerializer(
        data=request.data
    )

    if serializer.is_valid():

        

        try:
            latitude = request.data.get('latitude')
            longitude = request.data.get('longitude')

            
            employee_location = (
                float(latitude),
                float(longitude)
            )

            distance = geodesic(
                OFFICE_LOCATION,
                employee_location
            ).meters

            print("DISTANCE:", distance)

            if distance > 1000:

                print("OUTSIDE OFFICE")

                return Response({
                    'message':
                    'You are outside office location'
                })

           
            

            face_record = serializer.save()


            employee = verify_employee_face(
                face_record.image.path
            )

            

            if employee:

                existing_attendance = Attendance.objects.filter(
                    employee=employee,
                    date=date.today()
                ).first()

                if existing_attendance:

                    current_hour = datetime.now().hour

                    if existing_attendance.check_out:

                        return Response({
                            'message':
                            'Attendance Already Completed',
                            'employee':
                            employee.first_name
                        })

                    if current_hour < 17:

                        return Response({
                            'message':
                            'Already Checked In',
                            'employee':
                            employee.first_name
                        })

                    existing_attendance.check_out = (
                        datetime.now().time()
                    )

                    existing_attendance.save()

                    return Response({
                        'message':
                        'Check-Out Successful',
                        'employee':
                        employee.first_name
                    })

                Attendance.objects.create(
                    employee=employee,
                    date=date.today(),
                    check_in=datetime.now().time(),
                    status='Present'
                )

                return Response({
                    'message':
                    'Check-In Successful',
                    'employee':
                    employee.first_name
                })

            return Response({
                'message':
                'Face Not Recognized'
            })

        except Exception as e:

            print("ERROR OCCURRED:")
            print(str(e))

            return Response({
                'error': str(e)
            })

    else:

        print("SERIALIZER ERRORS:")
        print(serializer.errors)

        return Response(serializer.errors)
@api_view(['GET'])
def attendance_list(request):

    attendance = Attendance.objects.all()

    serializer = AttendanceSerializer(
        attendance,
        many=True
    )

    return Response(serializer.data)


def face_attendance_page(request):

    return render(
        request,
        'face_attendance.html'
    )
    
    
    
    
from django.http import HttpResponse
from openpyxl import Workbook
from .models import Attendance


def export_attendance_excel(request):

    wb = Workbook()

    # =====================================
    # SHEET 1 - ATTENDANCE HISTORY
    # =====================================

    ws1 = wb.active
    ws1.title = "Attendance History"

    ws1.append([
        "Employee",
        "Date",
        "Check In",
        "Check Out",
        "Status"
    ])

    attendances = Attendance.objects.select_related(
        'employee'
    ).all()

    for attendance in attendances:

        ws1.append([
            str(attendance.employee),
            str(attendance.date),
            str(attendance.check_in),
            str(attendance.check_out),
            attendance.status
        ])

    # =====================================
    # SHEET 2 - PAYROLL SUMMARY
    # =====================================

    ws2 = wb.create_sheet(
        title="Payroll Summary"
    )

    ws2.append([
        "Employee",
        "Present Days",
        "Late Days",
        "Absent Days",
        "Deduction",
        "Final Salary"
    ])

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

        # First 2 absences are free
        deductible_days = max(
            absent - 2,
            0
        )

        deduction = (
            deductible_days *
            per_day_salary
        )

        final_salary = (
            float(emp.salary) -
            deduction
        )

        ws2.append([
            str(emp),
            present,
            late,
            absent,
            round(deduction, 2),
            round(final_salary, 2)
        ])

    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )

    response[
        'Content-Disposition'
    ] = (
        'attachment; '
        'filename="attendance_payroll_report.xlsx"'
    )

    wb.save(response)

    return response