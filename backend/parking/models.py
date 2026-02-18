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


class Telemetry(models.Model):
    device = models.ForeignKey(Device, on_delete=models.CASCADE)
    voltage = models.FloatField()
    current = models.FloatField()
    power_factor = models.FloatField()
    timestamp = models.DateTimeField()
    
    class Meta:
        unique_together = ('device', 'timestamp')
        
    def power(self):
        return self.voltage * self.current * self.power_factor


class ParkingLog(models.Model):
    device = models.ForeignKey(Device, on_delete=models.CASCADE)
    is_occupied = models.BooleanField()
    timestamp = models.DateTimeField()
    

class Alert(models.Model):
    SEVERITY_CHOICES = [
        ('INFO', 'INFO'),
        ('WARNING', 'WARNING'),
        ('CRITICAL', 'CRITICAL'),
    ]

    device = models.ForeignKey(Device, on_delete=models.CASCADE)
    message = models.TextField()
    severity = models.CharField(max_length=20, choices=SEVERITY_CHOICES)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
