from django.urls import path
from myapp.views import *
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("",index,name="index"),
    path("reg",reg,name="reg"),
    path("display",display,name="display"),
    path("delete",delete_student,name="delete"),
    path("retrive",retrive,name="retrive")
]+static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)