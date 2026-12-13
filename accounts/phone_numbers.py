import unicodedata

import phonenumbers
from phonenumbers import (
    NumberParseException,
    PhoneNumberFormat,
    PhoneNumberType,
)

DEFAULT_PHONE_REGION = "IR"

ALLOWED_MOBILE_TYPES = (
    PhoneNumberType.MOBILE,
    PhoneNumberType.FIXED_LINE_OR_MOBILE,
)


def _convert_digits_to_ascii(value: str) -> str:
    """Convert Unicode decimal digits to ASCII digits."""
    return "".join(
        str(unicodedata.digit(character))
        if character.isdecimal()
        else character
        for character in value
    )


def normalize_phone_number(
    value: str,
    default_region: str = DEFAULT_PHONE_REGION,
) -> str:
    """Validate a mobile number and return its E.164 representation."""
    if not isinstance(value, str):
        raise TypeError("Phone number must be a string.")

    normalized_value = _convert_digits_to_ascii(value.strip())

    if not normalized_value:
        raise ValueError("Phone number cannot be empty.")

    try:
        parsed_number = phonenumbers.parse(
            normalized_value,
            default_region,
        )
    except NumberParseException as exc:
        raise ValueError("Enter a valid phone number.") from exc

    if parsed_number.extension:
        raise ValueError("Phone number extensions are not supported.")

    if not phonenumbers.is_valid_number(parsed_number):
        raise ValueError("Enter a valid phone number.")

    if phonenumbers.number_type(parsed_number) not in ALLOWED_MOBILE_TYPES:
        raise ValueError("Enter a valid mobile phone number.")

    return phonenumbers.format_number(
        parsed_number,
        PhoneNumberFormat.E164,
    )
