from django.db import models
from django.contrib.auth.models import User 

class Customer(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=11)

    def __str__(self) -> str:
        return f"user with {self.phone_number} and {self.user.username}"