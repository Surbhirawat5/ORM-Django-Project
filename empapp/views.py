from django.shortcuts import render
from empapp.models import EmployeeModel

from django.db.models import Q,Max,Min,Avg,Count,Sum

# Create your views here.
def all_employees(request):
    all_data = EmployeeModel.objects.all()
    context = {'all_data':all_data}
    return render(request,'all.html',context)


def filtered_employees (request):
    all_data = EmployeeModel.objects.filter(salary=40000)
    all_data = EmployeeModel.objects.filter(salary__gt = 77000)
    all_data = EmployeeModel.objects.filter(salary__gte = 77000)
    all_data = EmployeeModel.objects.filter(salary__lt = 15000)
    all_data = EmployeeModel.objects.filter(salary__lte = 15000)
    all_data = EmployeeModel.objects.filter(ename__icontains = 'w')
    all_data = EmployeeModel.objects.filter(ename__iexact = 'wajahat')
    all_data = EmployeeModel.objects.filter(id__in = [10,20,30])
    all_data = EmployeeModel.objects.filter(id__range = [10,20])
    all_data = EmployeeModel.objects.filter(salary__range = [12000,20000])
    print(EmployeeModel.objects.filter(salary__range = [12000, 20000]).count())
    all_data = EmployeeModel.objects.filter(salary__range = [12000,20000])
    all_data = EmployeeModel.objects.filter(
        Q(salary__range = [12000,20000]) & Q(id__range=[30,40]))
    all_data = EmployeeModel.objects.filter(
        Q(salary__range = [12000,15000]) | Q(id__range=[1,10]))
    
    
    all_data = EmployeeModel.objects.order_by('-salary')
    highest_sal = EmployeeModel.objects.order_by('-salary')[0]
    lowest_sal = EmployeeModel.objects.order_by('salary')[0]
    context = {'all_data': all_data, 'highest_sal':highest_sal, 'lowest_sal':lowest_sal}
    return render(request, 'filterd.html',context)


def employees_details(request):
    max_salary = EmployeeModel.objects.aggregate(max_salary = Max('salary'))
    min_salary = EmployeeModel.objects.aggregate(min_salary = Min('salary'))
    avg_salary = EmployeeModel.objects.aggregate(avg_salary = Avg('salary'))
    total_salary = EmployeeModel.objects.aggregate(total_salary = Sum('salary'))
    count_salary = EmployeeModel.objects.aggregate(count_salary = Count('salary'))
    
    context = {'max':max_salary,'min':min_salary,'avg':avg_salary,'total':total_salary,'count':count_salary}
    return render(request,'employee_details.html',context)