from django.urls import path
from .views import attendance_list,face_attendance,face_attendance_page
from .views import export_attendance_excel



urlpatterns = [

    path(
        '',
        attendance_list,
        name='attendance-api'
    ),
    path(
        'face/',
        face_attendance,
        name='face-attendance'
    ),
    
    path(

    'webcam/',

    face_attendance_page,

    name='face-webcam'
    ),
    path(
    'export-excel/',
    export_attendance_excel,
    name='export_attendance_excel'
    ),

]