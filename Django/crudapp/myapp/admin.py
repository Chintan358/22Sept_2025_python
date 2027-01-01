from django.contrib import admin
from myapp.models import *
# Register your models here.

class StudentView(admin.ModelAdmin):
    list_display=['id','name','email','age','image']
    
    list_filter=['name','email','age']
    
    search_fields=['name','email ']

admin.site.register(Student,StudentView)


