from rest_framework import generics
from .models import Appointment, MedicalRecord
from .serializers import AppointmentSerializer, MedicalRecordSerializer

# Existing ListCreate View
class AppointmentListCreate(generics.ListCreateAPIView):
    queryset = Appointment.objects.all().order_by('-date') # '-' means newest first
    serializer_class = AppointmentSerializer

# NEW: Detail View (Handles GET, PUT, PATCH, DELETE for a specific ID)
class AppointmentDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Appointment.objects.all()
    serializer_class = AppointmentSerializer

class MedicalRecordListCreate(generics.ListCreateAPIView):
    queryset = MedicalRecord.objects.all().order_by('-date')
    serializer_class = MedicalRecordSerializer

class MedicalRecordDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = MedicalRecord.objects.all()
    serializer_class = MedicalRecordSerializer