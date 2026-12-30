from django.shortcuts import render

# Create your views here.
def home(request):
    name='Shashikala'
    return render(request,'home.html',{'name':name})

def news(request):
    return render(request,'news.html')

def event(request):
    return render(request,'event.html')

def about(request):
    return render(request,'about.html')
