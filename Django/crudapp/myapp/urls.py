from django.urls import path
from myapp.views import *

urlpatterns = [
    path("",index,name="index"),
    path("reg",reg,name="reg"),
    path("display",display,name="display"),
    path("delete",delete_student,name="delete"),
    path("retrive",retrive,name="retrive")
]