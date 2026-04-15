import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE',"ORMproject.settings")

import django
django.setup()

from faker import Faker
f = Faker()

# print(f.first_name_male())

from empapp.models import EmployeeModel

def populate(n):
    for i in range(n):
        ename = f.name()
        email = f.email()
        age = f.random_int(min=20,max=60)
        city = f.city()
        address = f.address()
        company = f.company()
        salary = f.random_int(min=10000,max=80000)
        jobrole = f.job()
        
        EmployeeModel.objects.create(ename=ename, email=email, age=age, city=city, address=address, company=company, salary=salary, jobrole=jobrole)

n = int(input("Enter the no. of records--"))  
populate(n)      
print(f"{n} no. of records created successfully...!!")