from django.shortcuts import render



from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import Patient
from .serializers import PatientSerializer

class PatientListCreateView(generics.ListCreateAPIView):
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        """
        Set the created_by field to the authenticated user.
        """
        serializer.save(created_by=self.request.user)

    def get_queryset(self):
        """
        Return patients created only by the authenticated user.
        """
        return self.queryset.filter(created_by=self.request.user)

class PatientDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer
    permission_classes = [IsAuthenticated]
    lookup_field = 'pk'  

    def get_queryset(self):
        """
        Ensure users can only access their own patient records.
        """
        return self.queryset.filter(created_by=self.request.user)
