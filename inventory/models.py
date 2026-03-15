# Models for the inventory app
from django.db import models

# Department model
class Department(models.Model):
    DepartmentNumber = models.IntegerField(unique=True)
    DepartmentName = models.CharField(max_length=100)

    def __str__(self):
        return self.DepartmentName

# Product model
class Product(models.Model):
    ProductID = models.IntegerField(unique=True)
    ProductName = models.CharField(max_length=200)
    ProductNumber = models.CharField(max_length=50, unique=True)
    ProductDate = models.DateField()
    DepartmentNumber = models.ForeignKey(Department, on_delete=models.CASCADE)

    def __str__(self):
        return self.ProductName
