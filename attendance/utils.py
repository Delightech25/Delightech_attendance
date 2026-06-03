from datetime import date
from datetime import datetime

from .models import Attendance


def mark_attendance(employee):

    today = date.today()

    attendance = Attendance.objects.filter(
        employee=employee,
        date=today
    ).first()

    current_time = datetime.now().time()

    if attendance:

        attendance.check_out = current_time

        attendance.save()

        return "Check-out marked"

    else:

        status = "Present"

        if current_time.hour >= 10:
            status = "Late"

        Attendance.objects.create(
            employee=employee,
            date=today,
            check_in=current_time,
            status=status
        )

        return "Check-in marked"