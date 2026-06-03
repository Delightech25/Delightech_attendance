from .views import generate_payroll
from django.urls import path

urlpatterns = [
    path(
        'generate/',
        generate_payroll,
        name='generate_payroll'
    ),
]