from django.db import models

# Create your models here.
class StudentModel(models.Model):
    name=models.CharField(max_length=30)
    age=models.IntegerField()
    email=models.EmailField()
    address=models.TextField(max_length=50)

'''
Run these commands to create the database tables for the StudentModel:
    
    python manage.py makemigrations
    python manage.py migrate

'''    