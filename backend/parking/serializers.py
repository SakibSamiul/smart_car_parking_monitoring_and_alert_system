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