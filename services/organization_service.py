from fastapi import HTTPException
from repositories.person_repository import PersonRepository
from sqlalchemy.orm import Session

from mappers.organization_mapper import OrganizationMapper
from repositories.organization_repository import OrganizationRepository
from schemas.organization_schema import (
    OrganizationRequest,
    OrganizationResponse,
    OrganizationUpdateRequest
)


class OrganizationService:

    def __init__(self):
        self.repository = OrganizationRepository()
        self.mapper = OrganizationMapper()

    def create_organization(
        self,
        db: Session,
        request: OrganizationRequest
    ) -> OrganizationResponse:
        existing = self.repository.find_by_code(db, request.organizationCode)
        if existing:
            raise HTTPException(
                status_code=409,
                detail="Organization code already exists"
            )

        seen = set()
        for person in request.persons:
            email = person.emailDetails.primaryEmail.strip().lower()
            if email in seen or PersonRepository().primary_email_exists(db, email):
                raise HTTPException(status_code=409, detail="Duplicate primary email")
            seen.add(email)
        organization = self.mapper.to_entity(request)
        saved = self.repository.save(db, organization)
        return self.mapper.to_response(saved)

    def get_organization(
        self,
        db: Session,
        organization_id: int
    ) -> OrganizationResponse:
        organization = self.repository.find_by_id(db, organization_id)
        if organization is None:
            raise HTTPException(status_code=404, detail="Organization not found")

        return self.mapper.to_response(organization)

    def update_organization(
        self,
        db: Session,
        organization_id: int,
        request: OrganizationUpdateRequest
    ) -> OrganizationResponse:
        organization = self.repository.find_by_id(db, organization_id)
        if organization is None:
            raise HTTPException(status_code=404, detail="Organization not found")

        self.mapper.update_entity(organization, request)
        saved = self.repository.save(db, organization)
        return self.mapper.to_response(saved)

    def delete_organization(self, db: Session, organization_id: int) -> None:
        organization = self.repository.find_by_id(db, organization_id)
        if organization is None:
            raise HTTPException(status_code=404, detail="Organization not found")

        self.repository.delete(db, organization)
