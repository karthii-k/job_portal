from django.db import models
from django.contrib.auth.models import User
# Create your models here.


VEHICLE_CHOICES = [
    ('bike', 'Bike'),
    ('van', 'Van'),
    ('truck', 'Truck'),
]

STATUS_CHOICES = [
   ('open', 'Open'),
     ('closed', 'Closed')
     ]

class Company(models.Model):
    company_name=models.CharField(max_length=150)
    address=models.CharField(max_length=100)
    user=models.OneToOneField(User,on_delete=models.CASCADE,related_name='company')
    added_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.company_name

class Job(models.Model):
    job_title=models.CharField(max_length=100)
    company=models.ForeignKey(Company,on_delete=models.CASCADE,related_name='Jobs')
    description=models.CharField(max_length=150)
    salary=models.PositiveIntegerField()
    city=models.CharField(max_length=60)
    vehicle_requirement= models.CharField(max_length=10, choices=VEHICLE_CHOICES)
    status=models.CharField(max_length=100,choices=STATUS_CHOICES, default='open')
    created_at=models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.job_title


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    vehicle = models.CharField(max_length=10, choices=VEHICLE_CHOICES)
    city = models.CharField(max_length=60)
    experience = models.PositiveIntegerField(default=0)
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return self.user.username
    

class Application(models.Model):
    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name='applications')
    rider = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='applications')
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    applied_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.job)
     
    
