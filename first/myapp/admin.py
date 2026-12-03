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