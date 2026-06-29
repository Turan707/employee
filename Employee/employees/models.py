from django.db import models


class Employee(models.Model):
    full_name = models.CharField(max_length=64)
    age = models.IntegerField()
    salary = models.DecimalField(max_digits=9, decimal_places=0)
    is_manager = models.BooleanField(default=False)
    
    def __str__(self):
        return f'{self.full_name}'