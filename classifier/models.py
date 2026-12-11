from django.db import models
from django.contrib.auth.models import User


class UploadedImage(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    image = models.ImageField(
        upload_to='uploaded_images/'
    )

    predicted_class = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    confidence = models.FloatField(
        blank=True,
        null=True
    )

    detection_image = models.ImageField(
        upload_to='detection_results/',
        blank=True,
        null=True
    )

    detection_results = models.JSONField(
        blank=True,
        null=True
    )

    uploaded_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.user.username
    

    
