from pydantic import BaseModel, ConfigDict, field_validator
import re
from email_config import BLOCKED_PRIMARY_EMAIL_DOMAINS

def validate_email(value: str) -> str:
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", value.strip()):
        raise ValueError("Invalid email format")
    return value


class EmailDetailsRequest(BaseModel):
    primaryEmail: str
    secondaryEmail: str | None = None

    backupEmail: str | None = None

    @field_validator("primaryEmail")
    @classmethod
    def validate_primary(cls, value: str) -> str:
        validated = validate_email(value.strip().lower())

        if (
                validated.strip().lower().rsplit("@", 1)[1]
                in BLOCKED_PRIMARY_EMAIL_DOMAINS
        ):
            raise ValueError("Blocked primary email domain")

        return validated

    @field_validator("secondaryEmail", "backupEmail")
    @classmethod
    def validate_secondary(cls, value: str | None) -> str | None:
        return None if value is None else validate_email(value)

    @staticmethod
    def normalize_email_domain(email: str) -> str:
        return email.rsplit("@", 1)[-1].strip().lower()


class EmailDetailsResponse(BaseModel):
    backupEmail: str | None = None
    model_config = ConfigDict(from_attributes=True)

    primaryEmail: str
    secondaryEmail: str | None = None
