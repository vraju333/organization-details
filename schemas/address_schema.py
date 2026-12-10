from pydantic import BaseModel, ConfigDict, Field


class AddressRequest(BaseModel):
    line1: str
    line2: str | None = None
    city: str
    state: str
    postalCode: str = Field(pattern=r"^[0-9]{7}$")


class AddressResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    line1: str
    line2: str | None = None
    city: str
    state: str
    postalCode: str
