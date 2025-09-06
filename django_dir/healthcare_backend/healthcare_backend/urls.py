



from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import TemplateView

# if settings.DEBUG:
#     urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('apps.authentication.urls')),
    path('api/patients/', include('apps.patient_management.urls')),
    path('api/doctors/', include('apps.doctor_management.urls')),
    path('api/mappings/', include('apps.patient_doctor_mapping.urls')),
     path('', TemplateView.as_view(template_name='index.html'), name='home'),
]