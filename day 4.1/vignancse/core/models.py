from django.db import models

class student(models.Model):
    name=models.CharField(max_length=15)
    rollno=models.CharField(max_length=15)
    dept=models.CharField(max_length=15)
    age=models.IntegerField()
