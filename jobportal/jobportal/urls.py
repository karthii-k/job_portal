"""
URL configuration for jobportal project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.urls import path
from rest_framework.authtoken.views import ObtainAuthToken
from job_app.views import *

urlpatterns=[
    path('register',AddUser.as_view()),
    path('Token',ObtainAuthToken.as_view()),
    path('company',CompanyView.as_view()),
    path('company/<int:pk>',CompanyEditView.as_view()),
    path('jobs',JobView.as_view()),
    path('jobs/<int:pk>',JobView.as_view()),
    path('ridercreate',RiderProfileCreateView.as_view()),
    path('riderprofile',MyProfileView.as_view()),
    path('apply',ApplyView.as_view()),
    path('my-applications',MyApplicationsView.as_view()),
    path('companyapplications',CompanyApplicationsView.as_view()),
    path('applications/<int:pk>',ApplicationStatusView.as_view()),
]