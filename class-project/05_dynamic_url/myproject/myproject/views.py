from django.shortcuts import render
from django.http import HttpResponse 

def home(request):
    return render(request,'home.html')

def student1(request):
    return render(request,'student1.html')

def student2(request):
    return render(request,'student2.html')
def student3(request):
    return render(request,'student3.html')

def student(request,id):
    if id==1:
        return render(request,'student1.html')
    elif id==2:
        return render(request,'student2.html')
    elif id==3:
        return render(request,'student3.html')
    else:
        return HttpResponse("No Student details found")
    return