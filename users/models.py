from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    avatar_url = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.user.username


class WinPopupStyle(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    color = models.CharField(max_length=50, default="blue")
    message = models.CharField(max_length=200, default="You won!")
    animation = models.CharField(max_length=50, default="bounce")

    def __str__(self):
        return f"{self.user.username}'s popup style"
