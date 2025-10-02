# django imports
from django.db import models
from django.contrib.auth.models import AbstractBaseUser
from django.contrib.auth.models import BaseUserManager
from django.contrib.auth.models import PermissionsMixin

# local imports
from .validators import phone_validator


class UserProfileManager(BaseUserManager):
    def create_user(self, phone_number, first_name, last_name, email='', password=None):
        if not phone_number:
            raise ValueError('user must have a phone number')

        if not first_name:
            raise ValueError('user must have a first name')

        if not last_name:
            raise ValueError('user must have a last name')
        if email:
            email = self.normalize_email(email)
        user = self.model(phone_number=phone_number, email=email,
                          first_name=first_name, last_name=last_name)
        if password:
            user.set_password(password)
        else:
            user.set_unusable_password()
        user.save(using=self._db)
        return user

    def create_superuser(self, phone_number, first_name, last_name, password):
        superuser = self.create_user(phone_number=phone_number, first_name=first_name, last_name=last_name,
                                     password=password)
        superuser.is_superuser = True
        superuser.is_staff = True
        superuser.is_active = True
        superuser.save(using=self._db)
        return superuser


class UserProfile(AbstractBaseUser, PermissionsMixin):
    phone_number = models.CharField(max_length=11, unique=True, validators=[phone_validator,],
                                    verbose_name="Phone number")
    email = models.EmailField(
        max_length=225, blank=True, verbose_name="Email address", default='')
    first_name = models.CharField(max_length=225, verbose_name="First name")
    last_name = models.CharField(max_length=225, verbose_name="Last name")
    is_staff = models.BooleanField(default=False)
    is_active = models.BooleanField(default=False)

    objects = UserProfileManager()

    USERNAME_FIELD = 'phone_number'
    REQUIRED_FIELDS = ['first_name', 'last_name']

    def __str__(self):
        return self.phone_number

