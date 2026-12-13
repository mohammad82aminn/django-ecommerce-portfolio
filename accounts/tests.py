from django.test import SimpleTestCase

from accounts.phone_numbers import normalize_phone_number


class NormalizePhoneNumberTests(SimpleTestCase):
    def test_normalizes_iranian_local_number(self):
        result = normalize_phone_number("09121234567")
        self.assertEqual(result, "+989121234567")

    def test_normalizes_persian_digits(self):
        number = "\u06f0\u06f9\u06f1\u06f2\u06f1\u06f2\u06f3\u06f4\u06f5\u06f6\u06f7"
        result = normalize_phone_number(number)
        self.assertEqual(result, "+989121234567")

    def test_accepts_international_number(self):
        result = normalize_phone_number("+989121234567")
        self.assertEqual(result, "+989121234567")

    def test_rejects_invalid_number(self):
        with self.assertRaises(ValueError):
            normalize_phone_number("12345")

    def test_rejects_landline_number(self):
        with self.assertRaises(ValueError):
            normalize_phone_number("02188776655")

    def test_rejects_empty_number(self):
        with self.assertRaises(ValueError):
            normalize_phone_number("")

    def test_rejects_non_string_input(self):
        with self.assertRaises(TypeError):
            normalize_phone_number(None)
