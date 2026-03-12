from django.db import models

class Comment(models.Model):
    patient_name = models.CharField(max_length=100)
    pressure_value = models.FloatField()
    comment = models.TextField()
    clinician_reply = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.patient_name