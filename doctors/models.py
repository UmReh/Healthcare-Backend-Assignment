from django.db import models


class Doctor(models.Model):
    SPECIALIZATION_CHOICES = [
        ('Cardiologist', 'Cardiologist'),
        ('Dermatologist', 'Dermatologist'),
        ('Neurologist', 'Neurologist'),
        ('General', 'General'),
    ]

    name = models.CharField(max_length=255)
    specialization = models.CharField(
        max_length=100,
        choices=SPECIALIZATION_CHOICES
    )

    experience_years = models.PositiveIntegerField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name