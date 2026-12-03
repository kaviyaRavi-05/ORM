# Ex02 Django ORM Web Application
## Date: 3-12-2026
## Register Number: 26019300

## AIM
To develop a Django Application to store and retrieve data from a E-Commerce Website Database for Amazon or Flipkart using Object Relational Mapping(ORM).


## DESIGN STEPS

### STEP 1:
Clone the problem from GitHub

### STEP 2:
Create a new app in Django project

### STEP 3:
Enter the code for admin.py and models.py

### STEP 4:
Execute Django admin and create details for 10 books

## PROGRAM
```

admin.py

from django.contrib import admin
from .models import Car

class CarAdmin(admin.ModelAdmin):
    list_display = [
        'car_id',
        'name',
        'brand',
        'price',
        'year',
        'fuel_type',
        'transmission'
        ]

admin.site.register(Car, CarAdmin)

models.py

from django.db import models

class Car(models.Model):
    car_id = models.CharField(max_length=20)
    name = models.CharField(max_length=100)
    brand = models.CharField(max_length=100)
    price = models.IntegerField()
    year = models.IntegerField()
    fuel_type = models.CharField(max_length=50)
    transmission = models.CharField(max_length=50)

def __str__(self):
    return self.name

```



## OUTPUT

![alt text](<Screenshot 2026-12-03 113105.png>)



## RESULT
Thus the program for creating E-commerce website database using ORM hass been executed successfully
