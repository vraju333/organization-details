from models.organization import Organization
from schemas.organization_schema import (
    OrganizationRequest,
    OrganizationResponse,
    OrganizationUpdateRequest
)
from mappers.person_mapper import PersonMapper


class OrganizationMapper:

    def __init__(self):
        self.person_mapper = PersonMapper()

    def to_entity(self, request: OrganizationRequest) -> Organization:
        organization = Organization(
            organization_code=request.organizationCode,
            organization_name=request.organizationName,
            industry=request.industry
        )
        organization.persons = [
            self.person_mapper.to_entity(person_request)
            for person_request in request.persons
        ]
        return organization

    def update_entity(
        self,
        organization: Organization,
        request: OrganizationUpdateRequest
    ) -> Organization:
        organization.organization_name = request.organizationName
        organization.industry = request.industry
        return organization

    def to_response(self, organization: Organization) -> OrganizationResponse:
        return OrganizationResponse(
            id=organization.id,
            organizationCode=organization.organization_code,
            organizationName=organization.organization_name,
            industry=organization.industry,
            persons=[
                self.person_mapper.to_response(person)
                for person in organization.persons
            ]
        )
