from typing import ClassVar

from django.contrib.auth.models import AbstractUser
from django.db import models

from .managers import CustomUserManager


class CustomUser(AbstractUser):
    username = None

    phone_number = models.CharField(
        max_length=16,
        unique=True,
    )

    USERNAME_FIELD = "phone_number"
    REQUIRED_FIELDS = []

    objects: ClassVar[CustomUserManager] = (  # pyright: ignore[reportIncompatibleVariableOverride]
        CustomUserManager()
    )

    def __str__(self):
        return self.phone_number