from django.db import models

class Appointment(models.Model):
    # We map these fields to your React formData
    specialty = models.CharField(max_length=100)
    appointment_type = models.CharField(max_length=50) # 'Video' or 'Clinic'
    date = models.DateField()
    time = models.CharField(max_length=20)
    
    # Patient Details
    full_name = models.CharField(max_length=200)
    age = models.IntegerField()
    gender = models.CharField(max_length=20)
    address = models.TextField()
    
    # System fields
    status = models.CharField(max_length=20, default='Upcoming')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} - {self.specialty}"
    
class MedicalRecord(models.Model):
    CATEGORY_CHOICES = [
        ('Lab Result', 'Lab Result'),
        ('Prescription', 'Prescription'),
        ('Radiology', 'Radiology (X-Ray/MRI)'),
        ('Vaccination', 'Vaccination'),
        ('Discharge Summary', 'Discharge Summary'),
    ]
    
    PRIVACY_CHOICES = [
        ('Private', 'Private (Only Me)'),
        ('Shared', 'Shared (Visible to Doctors)'),
    ]

    title = models.CharField(max_length=200)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    date = models.DateField()
    hospital_name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    privacy = models.CharField(max_length=20, choices=PRIVACY_CHOICES, default='Private')
    
    file = models.FileField(upload_to='records/', null=True, blank=True) # Changed from file_url
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - {self.category}"