# accounts/models.py
from django.contrib.auth.models import AbstractUser
from django.db import models
from decimal import Decimal

#USER MODELS 
class CustomUser(AbstractUser):
    ROLE_CHOICES = (
        ('adopter', 'Adopter'),
        ('admin', 'Admin'),
    )
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='adopter')

#PET MODELS 
class Pet(models.Model):
    SPECIES_CHOICES = [("Dog", "Dog"), ("Cat", "Cat"), ("Rabbit", "Rabbit"), ("Bird", "Bird"), ("Other", "Other")]
    GENDER_CHOICES = [("Male", "Male"), ("Female", "Female"), ("Unknown", "Unknown")]
    STATE_CHOICES = [("NSW", "NSW"), ("ACT", "ACT"), ("VIC", "VIC"), ("QLD", "QLD")]
    STATUS_CHOICES = [("Available", "Available"), ("Pending", "Pending"), ("Adopted", "Adopted")]

    name = models.CharField(max_length=100)
    species = models.CharField(max_length=20, choices=SPECIES_CHOICES)
    breed = models.CharField(max_length=100, blank=True)
    age = models.PositiveIntegerField()
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to="pet_images/", blank=True, null=True)
    suburb = models.CharField(max_length=50)
    state = models.CharField(max_length=10, choices=STATE_CHOICES, default="NSW")
    adoption_fee = models.DecimalField(max_digits=8, decimal_places=2, default=Decimal("0.00"))
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="Available")
    date_added = models.DateTimeField(auto_now_add=True)
    adoption_date = models.DateField(blank=True, null=True)

    def __str__(self):
        return f"{self.name} ({self.species}) - {self.status}"




