from django.urls import path
from . import views

urlpatterns = [

    path(
        'login/',
        views.login_view,
        name='login'
    ),

    path(
        'dashboard/',
        views.dashboard,
        name='dashboard'
    ),
    
    path(
    'attendance/',
    views.attendance_page,
    name='attendance'
    ),
    
    path(
    'payroll/',
    views.payroll_page,
    name='payroll'
    ),
    
    path(
    'logout/',
    views.logout_view,
    name='logout'
    ),
    
    path(

    'attendance-history/',

    views.attendance_history,

    name='attendance_history'
    ),
    path(
    'admin-dashboard/',
    views.admin_dashboard,
    name='admin_dashboard'
    ),
    path(
        'edit_employee/<int:employee_id>/',
        views.edit_employee,
        name='edit_employee'
    ),

    path(
        'delete_employee/<int:employee_id>/',
        views.delete_employee,
        name='delete_employee'
    ),
]