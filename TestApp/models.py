
from django.db import models

# Create your models here.

class Student(models.Model):
    cin = models.CharField(max_length=8, unique=True)
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    DOB = models.DateField(blank=True, null=True)

    level = models.IntegerField(
        choices=[
            (1, '1ère année'),
            (2, '2ème année'),
            (3, '3ème année')
        ],
        default=1
    )

    email = models.EmailField(unique=True)

    def __str__(self):
        return self.first_name + " " + self.last_name
class Meta:
    verbose_name = "Student"
    verbose_name_plural = "Students"
    ordering = ['last_name', 'first_name']  