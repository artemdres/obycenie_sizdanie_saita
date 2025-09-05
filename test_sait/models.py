from django.db import models
from django.contrib.auth.models import AbstractUser
class Rabotniki(models.Model):
    ima=models.CharField(max_length=15)
    vozrast=models.IntegerField()
    dolznost=models.CharField(max_length=50)
    zarplata=models.DecimalField(max_digits=10, decimal_places=2)
    
    

class Book(models.Model):
    nazvanie_book=models.CharField(max_length=100)
    avtor=models.CharField(max_length=100)
    stranic=models.IntegerField()
    stoimost=models.DecimalField(max_digits=8, decimal_places=2 )
    
    
    
class Event(models.Model):
    nazvanie=models.CharField(max_length=50)
    data=models.DateField()
    opesanie=models.TextField()
    stimost=models.DecimalField(max_digits=9, decimal_places=2)
    
    
    
class Polzevotel(AbstractUser):
    pass 