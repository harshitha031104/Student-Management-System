from django.db import models

# Create your models here.
class Student(models.Model):
    roll_number = models.IntegerField(unique=True)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    course = models.CharField(max_length=100)
    date_of_birth = models.DateField()

    def __str__(self):
        return self.name