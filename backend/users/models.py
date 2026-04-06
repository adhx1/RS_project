from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    skills = models.TextField(blank=True, help_text="Comma separated skills")
    location = models.CharField(max_length=100, blank=True)
    experience = models.IntegerField(default=0, help_text="Years of experience")
    field = models.CharField(max_length=100, blank=True)
    expected_salary = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    education = models.CharField(max_length=200, blank=True)
    cv = models.FileField(upload_to='cvs/', blank=True, null=True)

    def __str__(self):
        return f"{self.user.username}'s Profile"
