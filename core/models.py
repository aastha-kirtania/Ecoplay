from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    ROLE_CHOICES = (
        ('student', 'Student'),
        ('teacher', 'Teacher'),
        ('admin', 'Admin'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='student')
    school_name = models.CharField(max_length=255, blank=True, null=True)
    eco_points = models.IntegerField(default=0)
    
    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"
