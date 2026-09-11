from pydantic import BaseModel, ConfigDict


class EmailDetailsRequest(BaseModel):
    primaryEmail: str
    secondaryEmail: str | None = None


class EmailDetailsResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    primaryEmail: str
    secondaryEmail: str | None = None
