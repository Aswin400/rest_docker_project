from django.db import models
from django.core.validators import MinValueValidator,MaxValueValidator

class Studentmanagement(models.Model) : 
    name = models.CharField(max_length=100)
    age = models.IntegerField(validators=[
        MinValueValidator(1),
        MaxValueValidator(30)
    ])
    department = models.TextField(null=True,default=None)
    gmail = models.EmailField()
    