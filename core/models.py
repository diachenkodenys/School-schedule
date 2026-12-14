from django.db import models

# Create your models here.
class Subject(models.Model):
    name= models.CharField(max_length=100,unique=True)
    description=models.TextField()


class Teacher(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    subject= models.ForeignKey(
        Subject,
        on_delete=models.SET_NULL,
        null=True,
        related_name="teachers"
    )