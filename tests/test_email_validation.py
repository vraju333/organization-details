import unittest
from pydantic import ValidationError
from schemas.email_schema import EmailDetailsRequest
from mappers.email_mapper import EmailDetailsMapper

class EmailTests(unittest.TestCase):
    def test_primary_email(self):
        with self.assertRaises(ValidationError):
            EmailDetailsRequest(primaryEmail="invalid")
    def test_secondary_email(self):
        with self.assertRaises(ValidationError):
            EmailDetailsRequest(primaryEmail="a@example.com", secondaryEmail="invalid")
    def test_normalization(self):
        entity = EmailDetailsMapper().to_entity(EmailDetailsRequest(primaryEmail=" A@EXAMPLE.COM "))
        self.assertEqual(entity.primary_email, "a@example.com")
        self.assertIsNone(entity.secondary_email)
