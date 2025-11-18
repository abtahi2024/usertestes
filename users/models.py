from django.db import models
from django.contrib.auth.models import AbstractUser,AbstractBaseUser
from users.managers import CustomUserManager
from cloudinary.models import CloudinaryField
# Create your models here.

class User(AbstractUser):
    username=None
    profile_image=CloudinaryField()
    email=models.EmailField(unique=True)
    address =models.TextField(blank=True,null=True)
    phone_number=models.IntegerField(blank=True,null=True)

    USERNAME_FIELD='email'
    REQUIRED_FIELDS=[]
    objects=CustomUserManager()
    def __str__(self):
        return self.email