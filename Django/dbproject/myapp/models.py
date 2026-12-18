from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=30)
    email = models.CharField(max_length=50)
    age = models.IntegerField()
    dob = models.DateField()
    fees = models.FloatField()
    is_active = models.BooleanField()
    
class Product(models.Model):
    name = models.CharField(max_length=30)
    price = models.FloatField()
    qty = models.IntegerField()