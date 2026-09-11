from pydantic import BaseModel

from schemas.person_schema import PersonRequest, PersonResponse


class OrganizationRequest(BaseModel):
    organizationCode: str
    organizationName: str
    industry: str | None = None
    persons: list[PersonRequest] = []


class OrganizationUpdateRequest(BaseModel):
    organizationName: str
    industry: str | None = None


class OrganizationResponse(BaseModel):
    id: int
    organizationCode: str
    organizationName: str
    industry: str | None = None
    persons: list[PersonResponse] = []
