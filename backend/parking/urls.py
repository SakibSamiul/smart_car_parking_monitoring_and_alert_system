from django.urls import path
from .views import *

urlpatterns = [
    path('facilities/', ParkingFacilityAPIView.as_view()),
    path('zones/', ParkingZoneAPIView.as_view()),
    path('devices/', DeviceAPIView.as_view()),
]
