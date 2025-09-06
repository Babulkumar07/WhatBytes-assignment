

from django.urls import path
from .views import PatientDoctorMappingListCreateView, PatientDoctorMappingDetailView, PatientDoctorMappingRemoveView

urlpatterns = [
    path('', PatientDoctorMappingListCreateView.as_view(), name='mapping-list-create'),
    path('<int:patient_id>/', PatientDoctorMappingDetailView.as_view(), name='mapping-detail'),
    path('remove/<int:pk>/', PatientDoctorMappingRemoveView.as_view(), name='mapping-remove'),
]