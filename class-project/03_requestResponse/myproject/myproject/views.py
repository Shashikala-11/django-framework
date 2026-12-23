from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    return HttpResponse('Hello, welcome to my project!')

def about(request):
    data='This is about page'
    return HttpResponse(data)

def contact(request):
    data1='<h1 style="color:tomato;">Contact Page</h1><p>Paragrap...</p>'
    return  HttpResponse(data1)

def add(request):
    a,b=10,20
    c=a+b
    return HttpResponse(c)

def profile(request):
    return render(request,'profile.html') # parameters: 1.request,2. templates html file name 3. dictionary data to be passed to html file

def login(request):
    return render(request,'login.html')

def bike(request):
    return render(request,'bike.html')