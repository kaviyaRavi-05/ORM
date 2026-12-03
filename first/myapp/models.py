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

