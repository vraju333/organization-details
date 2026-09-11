from pydantic import BaseModel, ConfigDict


class AddressRequest(BaseModel):
    line1: str
    line2: str | None = None
    city: str
    state: str
    postalCode: str


class AddressResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    line1: str
    line2: str | None = None
    city: str
    state: str
    postalCode: str
