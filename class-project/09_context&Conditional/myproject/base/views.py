from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request,'home.html',{'Name':'Shashikala','course':'Django Framework','Duration':'55 Days','Trainer':'Mohammad Airy Anwar'})

def about(request):
    data={
        'Name':'Shashikala',
        'Designation':'AIML Engineer',
        'salary':'55 LPA',
      
        }
    return render(request,'about.html',{'details':data})

def profile(request):
    profile={
        'name':'Shashikala',
        'age':18,
        'city':'Mumbai'
    }
    return render(request,'profile.html',{'profile':profile})