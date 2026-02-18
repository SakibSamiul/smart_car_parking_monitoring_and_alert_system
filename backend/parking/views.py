from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import *
from .serializers import *


class ParkingFacilityAPIView(APIView):
    
    def get(self, request):
        facilities = ParkingFacility.objects.all()
        serializer = ParkingFacilitySerializer(facilities, many=True)
        return Response(serializer.data)
    
    def post(self, request):
        serializer = ParkingFacilitySerializer(data=request.data)
        
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    
class ParkingZoneAPIView(APIView):

    def get(self, request):
        facility_id = request.GET.get('facility_id')

        zones = ParkingZone.objects.all()

        if facility_id:
            zones = zones.filter(facility_id=facility_id)

        serializer = ParkingZoneSerializer(zones, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ParkingZoneSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            facility = ParkingFacility.objects.get(
                id=serializer.validated_data['facility_id']
            )
        except ParkingFacility.DoesNotExist:
            return Response(
                {"error": "Parking facility not found"},
                status=status.HTTP_400_BAD_REQUEST
            )

        zone = ParkingZone.objects.create(
            facility=facility,
            name=serializer.validated_data['name'],
            daily_target=serializer.validated_data['daily_target']
        )

        return Response(
            ParkingZoneSerializer(zone).data,
            status=status.HTTP_201_CREATED
        )



class DeviceAPIView(APIView):
    def get(self, request):
        zone_id = request.GET.get('zone_id')
        devices = Device.objects.all()
        if zone_id:
            devices = devices.filter(zone_id=zone_id)
        serializer = DeviceSerializer(devices, many=True)
        return Response(serializer.data)
    
    def post(self, request):
        serializer = DeviceSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            zone = ParkingZone.objects.get(id=serializer.validated_data['zone_id'])
        except ParkingZone.DoesNotExist:
            return Response({"error": "Parking zone not found"}, status=status.HTTP_400_BAD_REQUEST)
        
        device = Device.objects.create(
            zone=zone,
            device_code = serializer.validated_data['device_code'],
            is_active = serializer.validated_data['is_active'],
            last_seen = serializer.validated_data.get('last_seen', None)
        )
        
        return Response(DeviceSerializer(device).data, status=status.HTTP_201_CREATED)