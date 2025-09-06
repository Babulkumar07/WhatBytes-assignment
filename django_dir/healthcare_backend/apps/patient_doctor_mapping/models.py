



from django.db import models
from apps.patient_management.models import Patient
from apps.doctor_management.models import Doctor

class PatientDoctorMapping(models.Model):
    """
    Maps a patient to a doctor.
    """
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='doctor_mappings')
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name='patient_mappings')
    assigned_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('patient', 'doctor')

    def __str__(self):
        return f"Patient: {self.patient.name} assigned to Doctor: {self.doctor.name}"
