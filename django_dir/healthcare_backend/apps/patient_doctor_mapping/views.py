from django.shortcuts import render



from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from .models import PatientDoctorMapping
from .serializers import PatientDoctorMappingSerializer
from apps.patient_management.models import Patient
from apps.doctor_management.models import Doctor

class PatientDoctorMappingListCreateView(generics.ListCreateAPIView):
    """
    API endpoint to list all patient-doctor mappings and assign a doctor to a patient.
    """
    queryset = PatientDoctorMapping.objects.all()
    serializer_class = PatientDoctorMappingSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        """
        Return mappings for patients created by the authenticated user.
        """
        return self.queryset.filter(patient__created_by=self.request.user)

    def create(self, request, *args, **kwargs):
        patient_id = request.data.get('patient')
        doctor_id = request.data.get('doctor')

        try:
            patient = Patient.objects.get(pk=patient_id, created_by=self.request.user)
            doctor = Doctor.objects.get(pk=doctor_id)
        except (Patient.DoesNotExist, Doctor.DoesNotExist):
            return Response({'error': 'Patient or Doctor not found.'}, status=status.HTTP_404_NOT_FOUND)
        
        
        if PatientDoctorMapping.objects.filter(patient=patient, doctor=doctor).exists():
            return Response({'error': 'Mapping already exists.'}, status=status.HTTP_400_BAD_REQUEST)

        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)

class PatientDoctorMappingDetailView(generics.RetrieveDestroyAPIView):
    """
    API endpoint to retrieve all doctors assigned to a specific patient.
    """
    queryset = PatientDoctorMapping.objects.all()
    serializer_class = PatientDoctorMappingSerializer
    permission_classes = [IsAuthenticated]
    lookup_field = 'patient_id'

    def get_queryset(self):
        """
        Ensure users can only view mappings for their own patients.
        """
        return self.queryset.filter(patient__created_by=self.request.user)

class PatientDoctorMappingRemoveView(generics.DestroyAPIView):
    """
    API endpoint to remove a doctor from a patient.
    """
    queryset = PatientDoctorMapping.objects.all()
    permission_classes = [IsAuthenticated]
    lookup_field = 'pk'

    def get_queryset(self):
        """
        Ensure users can only delete mappings for their own patients.
        """
        return self.queryset.filter(patient__created_by=self.request.user)
