from django.urls import path
from .views import AppointmentListCreate, AppointmentDetail, MedicalRecordListCreate, MedicalRecordDetail

urlpatterns = [
    path('api/appointments/', AppointmentListCreate.as_view()),
    path('api/appointments/<int:pk>/', AppointmentDetail.as_view()),
    # New endpoints
    path('api/medical-records/', MedicalRecordListCreate.as_view()),
    path('api/medical-records/<int:pk>/', MedicalRecordDetail.as_view()),
]