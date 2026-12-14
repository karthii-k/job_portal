from rest_framework.generics import CreateAPIView,ListAPIView,RetrieveAPIView,DestroyAPIView,UpdateAPIView,RetrieveUpdateAPIView
from rest_framework.exceptions import ValidationError
from job_app.serializer import *
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated


class AddUser(CreateAPIView,):
    serializer_class=UserSerializer


class CompanyView(CreateAPIView,ListAPIView):
    serializer_class=CompanySerializer
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]
    queryset=Company.objects.all()

    def perform_create(self,serializer):
        if Company.objects.filter(user=self.request.user).exists():
            raise ValidationError('Company already exists for this user')
        serializer.save(user=self.request.user)


class CompanyEditView(UpdateAPIView,DestroyAPIView):
    serializer_class=CompanySerializer
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]

    def get_queryset(self):
        return Company.objects.filter(user=self.request.user)


class JobView(CreateAPIView,UpdateAPIView,DestroyAPIView,ListAPIView):
    serializer_class=JobSerializer
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]

    def get_queryset(self):
        if self.request.method in ['PUT','PATCH','DELETE']:
            return Job.objects.filter(company__user=self.request.user)
        jobs=Job.objects.filter(status='open')
        city=self.request.query_params.get('city')
        vehicle=self.request.query_params.get('vehicle')
        if city:
            jobs=jobs.filter(city__iexact=city)
        if vehicle:
            jobs=jobs.filter(vehicle_requirement=vehicle)
        return jobs

    def perform_create(self,serializer):
        try:
            company=self.request.user.company
        except Company.DoesNotExist:
            raise ValidationError('Create a company first')
        serializer.save(company=company)


class RiderProfileCreateView(CreateAPIView):
    serializer_class=UserProfileSerializer
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]

    def perform_create(self,serializer):
        if UserProfile.objects.filter(user=self.request.user).exists():
            raise ValidationError('Profile already exists')
        serializer.save(user=self.request.user)


class MyProfileView(RetrieveAPIView,UpdateAPIView):
    serializer_class=UserProfileSerializer
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]

    def get_object(self):
        return UserProfile.objects.get(user=self.request.user)


class ApplyView(CreateAPIView):
    serializer_class=ApplicationSerializer
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]

    def perform_create(self,serializer):
        try:
            rider=self.request.user.profile
        except UserProfile.DoesNotExist:
            raise ValidationError('Create a rider profile first')
        job=serializer.validated_data['job']
        if job.status!='open':
            raise ValidationError('This job is closed')
        if Application.objects.filter(job=job,rider=rider).exists():
            raise ValidationError('You already applied for this job')
        serializer.save(rider=rider)


class MyApplicationsView(ListAPIView):
    serializer_class=ApplicationSerializer
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]

    def get_queryset(self):
        return Application.objects.filter(rider__user=self.request.user)


class CompanyApplicationsView(ListAPIView):
    serializer_class=ApplicationSerializer
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]

    def get_queryset(self):
        return Application.objects.filter(job__company__user=self.request.user)


class ApplicationStatusView(UpdateAPIView):
    serializer_class=ApplicationStatusSerializer
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]

    def get_queryset(self):
        return Application.objects.filter(job__company__user=self.request.user)