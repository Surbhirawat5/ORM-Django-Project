from django.contrib import admin
from empapp.models import EmployeeModel
# Register your models here.

class EmployeeModelAdmin(admin.ModelAdmin):
    list_display = ['id','ename','email','age','city','address','company','salary','jobrole']
    search_fields = ['jobrole']
    
admin.site.register(EmployeeModel,EmployeeModelAdmin)    