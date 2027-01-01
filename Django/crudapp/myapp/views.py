from django.shortcuts import render,redirect
from myapp.models import *
import os
# Create your views here.
def index(request):
    return render(request,"index.html")

def reg(request):
    if request.method=='POST':
        data = request.POST
        id = data.get("id")
        uname = data.get("uname")
        email = data.get("email")
        age = data.get("age")
        image = request.FILES.get("image")
        print(image)
        if id :
            st = Student.objects.get(id=id)
            st.name = uname
            st.email=email
            st.age = age
            if image is not None:
                if st.image:
                    os.remove(st.image.path)
                st.image=image
            st.save()
            
            return render(request,"index.html",{"msg":"Update successful "})
        else:
        
            Student.objects.create(name=uname,email=email,age=age,image=image)
            return render(request,"index.html",{"msg":"Registration successful "})
    
    
def display(request):
    students = Student.objects.all()
    return render(request,"display.html",{"students":students})

def delete_student(request):
    id = request.GET.get("id")
    student = Student.objects.get(id=id)
    student.delete()
    os.remove(student.image.path)
    return redirect("display")


def retrive(request):
    id = request.GET.get("id")
    student = Student.objects.get(id=id)
    return render(request,"index.html",{"student":student})