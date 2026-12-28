from django.shortcuts import render,redirect
from myapp.models import *
# Create your views here.
def index(request):
    return render(request,"index.html")

def reg(request):
    if request.method=='POST':
        data = request.POST
        uname = data.get("uname")
        email = data.get("email")
        age = data.get("age")
        
        Student.objects.create(name=uname,email=email,age=age)
        
        return render(request,"index.html",{"msg":"Registration successful "})
    
    
def display(request):
    students = Student.objects.all()
    return render(request,"display.html",{"students":students})

def delete_student(request):
    id = request.GET.get("id")
    student = Student.objects.get(id=id)
    student.delete()
    return redirect("display")