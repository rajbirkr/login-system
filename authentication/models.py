from django.utils import timezone  # added to use timezone.now() for date_added field
from django.db import models

# Create your models here.

class user_info(models.Model):
    username = models.CharField(max_length=100)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(max_length=100)
    password = models.CharField(max_length=100)
    confirm_password = models.CharField(max_length=100)
    date_added = models.DateTimeField(default=timezone.now)  # Use timezone.now() to set the default value to the current date and time

    def __str__(self):
        return self.username