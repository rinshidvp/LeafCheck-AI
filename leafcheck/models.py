from django.db import models
from django.contrib.auth.models import User


class LeafScan(models.Model):
    CONDITION_CHOICES = [
        ('Early Blight', 'Early Blight'),
        ('Late Blight', 'Late Blight'),
        ('Healthy', 'Healthy'),
        ('Uncertain', 'Uncertain'),
    ]

    STATUS_CHOICES = [
        ('Needs Inspection', 'Needs Inspection'),
        ('Expert Referral', 'Expert Referral'),
        ('Cleared', 'Cleared'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='leaf_scans')
    plant_id = models.CharField(max_length=50)
    field_zone = models.CharField(max_length=100)
    image = models.ImageField(upload_to='leaf_uploads/')
    predicted_label = models.CharField(max_length=40, choices=CONDITION_CHOICES)
    confidence = models.FloatField(default=0.0)
    review_status = models.CharField(max_length=40, choices=STATUS_CHOICES)
    scanned_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-scanned_at', 'plant_id']

    def __str__(self):
        return f"{self.plant_id} ({self.field_zone}) - {self.predicted_label} [{self.confidence:.1f}%]"
