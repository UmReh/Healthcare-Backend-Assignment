from django.urls import path
from rest_framework.routers import DefaultRouter

from .views import (
    PatientDoctorMappingViewSet,
    PatientDoctorsView
)

router = DefaultRouter()
router.register(
    r'',
    PatientDoctorMappingViewSet
)

urlpatterns = router.urls + [
    path(
        'patient/<int:patient_id>/',
        PatientDoctorsView.as_view(),
        name='patient-doctors'
    ),
]