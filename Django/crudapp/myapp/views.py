from django.shortcuts import render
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