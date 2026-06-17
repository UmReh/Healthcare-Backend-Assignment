from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response

from .models import PatientDoctorMapping
from .serializers import PatientDoctorMappingSerializer


class PatientDoctorMappingViewSet(viewsets.ModelViewSet):
    queryset = PatientDoctorMapping.objects.all()
    serializer_class = PatientDoctorMappingSerializer
    permission_classes = [IsAuthenticated]


class PatientDoctorsView(APIView):

    def get(self, request, patient_id):

        mappings = PatientDoctorMapping.objects.filter(
            patient_id=patient_id
        )

        serializer = PatientDoctorMappingSerializer(
            mappings,
            many=True
        )

        return Response(serializer.data)