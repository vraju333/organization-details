from pydantic import BaseModel

from schemas.address_schema import AddressRequest, AddressResponse
from schemas.email_schema import EmailDetailsRequest, EmailDetailsResponse


class PersonRequest(BaseModel):
    firstName: str
    lastName: str
    role: str | None = None
    emailDetails: EmailDetailsRequest
    address: AddressRequest


class PersonUpdateRequest(BaseModel):
    firstName: str
    lastName: str
    role: str | None = None
    emailDetails: EmailDetailsRequest
    address: AddressRequest


class PersonResponse(BaseModel):
    id: int
    firstName: str
    lastName: str
    role: str | None = None
    emailDetails: EmailDetailsResponse | None = None
    address: AddressResponse | None = None
