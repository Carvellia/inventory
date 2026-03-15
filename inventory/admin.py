# Register models with Django admin site
from django.contrib import admin
from .models import Department, Product

# Register Department model
@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ['DepartmentNumber', 'DepartmentName']

# Register Product model
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['ProductID', 'ProductName', 'ProductNumber', 'ProductDate', 'DepartmentNumber']
    search_fields = ['ProductName', 'ProductNumber']
