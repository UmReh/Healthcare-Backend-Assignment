from rest_framework import serializers
from .models import Patient


class PatientSerializer(serializers.ModelSerializer):

    class Meta:
        model = Patient
        fields = '__all__'
        read_only_fields = ['created_by', 'created_at']

    def validate_age(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "Age must be greater than zero."
            )
        return value