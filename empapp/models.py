from django.db import models

# Create your models here.
class EmployeeModel(models.Model):
    ename = models.CharField(max_length=100)
    email = models.EmailField()
    age = models.IntegerField()
    city = models.CharField(max_length=100,null=True)
    address = models.TextField()
    company = models.CharField(null=True)
    salary = models.IntegerField(null=True)
    jobrole = models.CharField(max_length=100,null=True)