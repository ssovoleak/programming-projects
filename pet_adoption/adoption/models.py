from django.db import models
from accounts.models import Pet  
from django.conf import settings

class AdoptionApplication(models.Model):
    application_id = models.AutoField(primary_key=True)

    animal = models.ForeignKey(
        Pet,
        on_delete=models.CASCADE,
        related_name='applications'
    )

    adopter = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='applications'
    )

    reviewer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='reviewed_applications'
    )

    application_date = models.DateField(auto_now_add=True)
    application_reason = models.TextField()

    DECISION_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
    ]
    decision = models.CharField(
        max_length=10,
        choices=DECISION_CHOICES,
        default='Pending'
    )

    # --- NEW FIELDS ---
    suburb = models.CharField(max_length=50, blank=True)
    state = models.CharField(max_length=10, blank=True)
    yard_size = models.CharField(max_length=10, blank=True)
    dwelling_type = models.CharField(max_length=20, blank=True)
    home_ownership = models.CharField(max_length=20, blank=True)
    children = models.CharField(max_length=20, blank=True)
    other_pets = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return f"{self.animal.name} adopted by {self.adopter.username}"

