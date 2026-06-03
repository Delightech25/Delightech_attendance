from django.urls import path

from .views import employee_list
from .views import add_employee


urlpatterns = [

    path(
        '',
        employee_list,
        name='employee-api'
    ),
    path(
        'add/',
        add_employee,
        name='add_employee'
    ),
]