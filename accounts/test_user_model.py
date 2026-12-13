from django.db import IntegrityError, transaction
from django.test import TestCase

from .models import CustomUser


class CustomUserTests(TestCase):
    def test_create_user(self):
        user = CustomUser.objects.create_user(
            phone_number="09121234567",
            password="TestPassword123!",
        )

        self.assertEqual(user.phone_number, "+989121234567")
        self.assertFalse(user.is_staff)
        self.assertFalse(user.is_superuser)
        self.assertTrue(user.is_active)

    def test_password_is_hashed(self):
        password = "TestPassword123!"

        user = CustomUser.objects.create_user(
            phone_number="09121234567",
            password=password,
        )

        self.assertNotEqual(user.password, password)
        self.assertTrue(user.check_password(password))

    def test_duplicate_phone_number(self):
        CustomUser.objects.create_user(
            phone_number="09121234567",
            password="TestPassword123!",
        )

        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                CustomUser.objects.create_user(
                    phone_number="+989121234567",
                    password="AnotherPassword123!",
                )

    def test_invalid_phone_number(self):
        with self.assertRaises(ValueError):
            CustomUser.objects.create_user(
                phone_number="123",
                password="TestPassword123!",
            )

    def test_create_superuser(self):
        user = CustomUser.objects.create_superuser(
            phone_number="09121234567",
            password="AdminPassword123!",
        )

        self.assertTrue(user.is_staff)
        self.assertTrue(user.is_superuser)
        self.assertTrue(user.is_active)

    def test_superuser_requires_staff_permission(self):
        with self.assertRaises(ValueError):
            CustomUser.objects.create_superuser(
                phone_number="09121234567",
                password="AdminPassword123!",
                is_staff=False,
            )

    def test_superuser_requires_superuser_permission(self):
        with self.assertRaises(ValueError):
            CustomUser.objects.create_superuser(
                phone_number="09121234567",
                password="AdminPassword123!",
                is_superuser=False,
            )