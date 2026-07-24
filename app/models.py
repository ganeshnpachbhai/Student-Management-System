from django.db import models

# Create your models here.
class Student(models.Model):
    name=models.CharField(max_length=100)
    dob=models.DateField()
    mobileno=models.IntegerField()
    rollno=models.IntegerField()
    course=models.CharField(max_length=100)
    standard=models.CharField(max_length=50)
    def __str__(self):
        return self.name