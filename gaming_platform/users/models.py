from django.contrib.auth.models import AbstractUser
from django.db import models
class User(AbstractUser):
    balance = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    profile_picture = models.ImageField(upload_to='profile_pics/', blank=True, null=True)
