from rest_framework import serializers
from job_app.models import *


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=['id','username','email','password','date_joined']
        read_only_fields=['id',]
    def create(self,validated__data):
            return User.objects.create_user(**validated__data)

class CompanySerializer(serializers.ModelSerializer):
    class Meta:
        model=Company
        fields='__all__'
        read_only_fields=['id','added_at','user']

class JobSerializer(serializers.ModelSerializer):
     class Meta:
          model=Job
          fields='__all__'
          read_only_fields=['created_at','company']

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model=UserProfile
        fields='__all__'
        read_only_fields=['id','user']

class ApplicationSerializer(serializers.ModelSerializer):
    class Meta:
        model=Application
        fields='__all__'
        read_only_fields=['id','rider','status','applied_at']

class ApplicationStatusSerializer(serializers.ModelSerializer):
    class Meta:
        model=Application
        fields=['status']