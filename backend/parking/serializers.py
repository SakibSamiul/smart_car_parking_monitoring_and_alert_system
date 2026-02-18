from rest_framework import serializers
from .models import *

class ParkingFacilitySerializer(serializers.ModelSerializer):
    class Meta:
        model = ParkingFacility
        fields = ['id', 'name', 'location']


class ParkingZoneSerializer(serializers.ModelSerializer):
    facility_id = serializers.IntegerField(write_only=True)
    facility_name = serializers.SerializerMethodField()
        
    class Meta:
        model = ParkingZone
        fields = ['id', 'name', 'daily_target', 'facility_id', 'facility_name']
        
    
    def get_facility_name(self, obj):
        return obj.facility.name
    
    
class DeviceSerializer(serializers.ModelSerializer):
    zone_id = serializers.IntegerField(write_only=True)
    zone_name = serializers.CharField(source='zone.name', read_only=True)
    
    class Meta:
        model = Device
        fields = ['id', 'device_code', 'is_active', 'last_seen', 'zone_id', 'zone_name']