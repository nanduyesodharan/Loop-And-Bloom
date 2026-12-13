from django.db import models

from django.contrib.auth.models import AbstractUser

from products.models import BaseClass

# Create your models here.

class RoleChoices(models.TextChoices):

    ADMIN = 'Admin','Admin'

    USER = 'User','User'

class Profile(AbstractUser):

    role = models.CharField(max_length=10,choices=RoleChoices.choices)

    phone=models.CharField(max_length=13,null=True,blank=True)

    phone_verified=models.BooleanField(default=False)

    class Meta:

        verbose_name = 'Profiles'

        verbose_name_plural = 'Profiles'

    def __str__(self):
        
        return self.username
    
class OTP(BaseClass):

    profile=models.OneToOneField('profile',on_delete=models.CASCADE)

    otp=models.CharField(max_length=4)

    email_otp=models.CharField(max_length=4)

    email_otp_verified=models.BooleanField(default=False)

    class Meta:

        verbose_name='OTPs'

        verbose_name_plural='OTPs'

    def __str__(self):

        return f'{self.profile.username}otp'