from django.contrib.auth.forms import AdminUserCreationForm, UserChangeForm
from django.core.exceptions import ValidationError

from .models import CustomUser
from .phone_numbers import normalize_phone_number


def _clean_phone_number(value: str) -> str:
    try:
        return normalize_phone_number(value)
    except ValueError as exc:
        raise ValidationError(str(exc)) from exc


class CustomUserCreationForm(AdminUserCreationForm):
    class Meta:
        model = CustomUser
        fields = ("phone_number",)

    def clean_phone_number(self) -> str:
        return _clean_phone_number(self.cleaned_data["phone_number"])


class CustomUserChangeForm(UserChangeForm):
    class Meta:
        model = CustomUser
        fields = "__all__"

    def clean_phone_number(self) -> str:
        return _clean_phone_number(self.cleaned_data["phone_number"])