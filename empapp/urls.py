from django.urls import path
from empapp import views

urlpatterns = [
    path('all/',views.all_employees,name='all_employees'),
    path('filterd/',views.filtered_employees,name='filterd_employees'),
    path('summary/',views.employees_details,name='employee_detail'),
]