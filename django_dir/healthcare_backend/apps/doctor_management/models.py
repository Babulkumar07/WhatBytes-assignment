



from django.db import models
from django.contrib.auth.models import User

class Doctor(models.Model):
    """
    Represents a doctor record.
    """
    name = models.CharField(max_length=255)
    specialty = models.CharField(max_length=255)
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    email = models.EmailField(unique=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='doctors')

    def __str__(self):
        return f"Dr. {self.name} ({self.specialty})"