from django.db import models
from django.contrib.auth.hashers import make_password
from django.contrib.auth.models import AbstractUser

class SystemUser(AbstractUser):
    username = models.CharField(max_length=50, unique=True)
    email = models.EmailField(blank=False, max_length=320, unique=True)
    validate_email = models.BooleanField(default=False)
    
    def __str__(self):
        return self.username
    
    def save(self, *args, **kwargs):
        self.password = make_password(self.password)
        super().save(*args, **kwargs)

class Task(models.Model):
    name = models.CharField(max_length=250)
    description = models.TextField(max_length=1000)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    user = models.ForeignKey(SystemUser, on_delete=models.CASCADE)
    status = models.BooleanField(default=True)

class SubTask(models.Model):
    description = models.CharField(max_length=250)
    registrarion_date = models.DateTimeField()
    due_date = models.DateField()
    status = models.BooleanField(default=False)
    group_task = models.ForeignKey(Task, on_delete=models.CASCADE)
    