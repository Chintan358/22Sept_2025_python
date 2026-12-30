from django.urls import *
from myapp.views import *

urlpatterns = [
    path("",user_login,name="login"),
    path("reg",user_reg,name="reg"),
    path("home",home,name="home"),
    path("logout",user_logout,name="logout")
]