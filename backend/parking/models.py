from django.db import models
from django.db.models import Max

# Create your models here.

class ParkingFacility(models.Model):
    name = models.CharField(max_length=70)
    location = models.CharField(max_length=100)
    
    def __str__(self):
        return self.name
    

class ParkingZone(models.Model):
    facility = models.ForeignKey(ParkingFacility, on_delete=models.CASCADE)
    name = models.CharField(max_length=70)
    daily_target = models.IntegerField(default=100)
    
    def __str__(self):
        return f"{self.facility.name}-{self.name}"


class Device(models.Model):
    zone = models.ForeignKey(ParkingZone, on_delete=models.CASCADE)
    device_code = models.CharField(max_length=100, unique=True)
    is_active = models.BooleanField()
    last_seen = models.DateTimeField(null=True, blank=True)
    
    def __str__(self):
        return self.device_code
