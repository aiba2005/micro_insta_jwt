from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator
from phonenumber_field.modelfields import PhoneNumberField

class UserProfile(AbstractUser):
    phone_number = PhoneNumberField(null=True, blank=True)
    age = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(18), MaxValueValidator(65)],
        null=True, blank=True
    )
    bio = models.TextField(null=True, blank=True)
    image = models.ImageField(upload_to="user_images/", null=True, blank=True)
    website = models.URLField(null=True, blank=True)

    def __str__(self):
        return self.username
