from django.test import TestCase
from django.urls import reverse

from .forms import CustomUserChangeForm, CustomUserCreationForm
from .models import CustomUser


TEST_PASSWORD = "Saffron!River82"


class CustomUserFormTests(TestCase):
    def setUp(self):
        self.data = {
            "phone_number": "09121234567",
            "usable_password": "true",
            "password1": TEST_PASSWORD,
            "password2": TEST_PASSWORD,
        }

    def test_creation_form_accepts_valid_data(self):
        form = CustomUserCreationForm(data=self.data)

        self.assertTrue(form.is_valid(), str(form.errors))

        form.save()

        user = CustomUser.objects.get(
            phone_number="+989121234567",
        )

        self.assertTrue(user.check_password(TEST_PASSWORD))

    def test_creation_form_rejects_invalid_phone(self):
        self.data["phone_number"] = "123"

        form = CustomUserCreationForm(data=self.data)

        self.assertFalse(form.is_valid())
        self.assertIn("phone_number", form.errors)

    def test_creation_form_rejects_duplicate_phone(self):
        CustomUser.objects.create_user(
            phone_number="+989121234567",
            password=TEST_PASSWORD,
        )

        form = CustomUserCreationForm(data=self.data)

        self.assertFalse(form.is_valid())
        self.assertIn("phone_number", form.errors)

    def test_creation_form_rejects_password_mismatch(self):
        self.data["password2"] = "DifferentPassword82!"

        form = CustomUserCreationForm(data=self.data)

        self.assertFalse(form.is_valid())
        self.assertIn("password2", form.errors)

    def test_change_form_normalizes_phone(self):
        user = CustomUser.objects.create_user(
            phone_number="09121234567",
            password=TEST_PASSWORD,
        )

        form = CustomUserChangeForm(
            instance=user,
            data={
                "phone_number": "09121234568",
                "is_active": True,
                "date_joined": user.date_joined,
            },
        )

        self.assertTrue(form.is_valid(), str(form.errors))

        form.save()
        user.refresh_from_db()

        self.assertEqual(user.phone_number, "+989121234568")
        self.assertTrue(user.check_password(TEST_PASSWORD))


class CustomUserAdminTests(TestCase):
    def test_superuser_can_add_user(self):
        admin_user = CustomUser.objects.create_superuser(
            phone_number="09121234569",
            password=TEST_PASSWORD,
        )

        self.client.force_login(admin_user)

        url = reverse("admin:accounts_customuser_add")

        response = self.client.get(url)

        self.assertEqual(response.status_code, 200)

        response = self.client.post(
            url,
            {
                "phone_number": "09121234567",
                "usable_password": "true",
                "password1": TEST_PASSWORD,
                "password2": TEST_PASSWORD,
                "_save": "Save",
            },
        )

        self.assertEqual(response.status_code, 302)

        user = CustomUser.objects.get(
            phone_number="+989121234567",
        )

        self.assertTrue(user.check_password(TEST_PASSWORD))
        self.assertFalse(user.is_staff)
        self.assertFalse(user.is_superuser)

        change_url = reverse(
            "admin:accounts_customuser_change",
            args=[user.pk],
        )

        response = self.client.get(change_url)

        self.assertEqual(response.status_code, 200)

    def test_regular_user_cannot_access_admin(self):
        user = CustomUser.objects.create_user(
            phone_number="09121234567",
            password=TEST_PASSWORD,
        )

        self.client.force_login(user)

        response = self.client.get(reverse("admin:index"))

        self.assertEqual(response.status_code, 302)
        self.assertIn(
            "/admin/login/",
            response.headers["Location"],
        )