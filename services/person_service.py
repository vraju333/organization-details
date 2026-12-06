from fastapi import HTTPException
from sqlalchemy.orm import Session

from mappers.address_mapper import AddressMapper
from mappers.email_mapper import EmailDetailsMapper
from mappers.person_mapper import PersonMapper
from models.address import Address
from models.email_details import EmailDetails
from repositories.organization_repository import OrganizationRepository
from repositories.person_repository import PersonRepository
from schemas.address_schema import AddressRequest
from schemas.email_schema import EmailDetailsRequest
from schemas.person_schema import PersonRequest, PersonResponse, PersonUpdateRequest


class PersonService:

    def __init__(self):
        self.organization_repository = OrganizationRepository()
        self.person_repository = PersonRepository()
        self.person_mapper = PersonMapper()
        self.email_mapper = EmailDetailsMapper()
        self.address_mapper = AddressMapper()

    def add_person(
        self,
        db: Session,
        organization_id: int,
        request: PersonRequest
    ) -> PersonResponse:
        organization = self.organization_repository.find_by_id(db, organization_id)
        if organization is None:
            raise HTTPException(status_code=404, detail="Organization not found")

        self._check_primary_email(db, request.emailDetails.primaryEmail)
        person = self.person_mapper.to_entity(request)
        organization.persons.append(person)
        db.commit()
        db.refresh(person)

        saved = self.person_repository.find_by_id(db, person.id)
        return self.person_mapper.to_response(saved)

    def update_person(
        self,
        db: Session,
        organization_id: int,
        person_id: int,
        request: PersonUpdateRequest
    ) -> PersonResponse:
        person = self._get_person_for_organization(
            db,
            organization_id,
            person_id
        )

        self._check_primary_email(db, request.emailDetails.primaryEmail, person_id)
        self.person_mapper.update_entity(person, request)
        saved = self.person_repository.save(db, person)
        return self.person_mapper.to_response(saved)

    def delete_person(
        self,
        db: Session,
        organization_id: int,
        person_id: int
    ) -> None:
        person = self._get_person_for_organization(
            db,
            organization_id,
            person_id
        )
        self.person_repository.delete(db, person)

    def update_email(
        self,
        db: Session,
        organization_id: int,
        person_id: int,
        request: EmailDetailsRequest
    ) -> PersonResponse:
        person = self._get_person_for_organization(
            db,
            organization_id,
            person_id
        )

        self._check_primary_email(db, request.primaryEmail, person_id)
        if person.email_details is None:
            person.email_details = EmailDetails()

        self.email_mapper.update_entity(person.email_details, request)
        saved = self.person_repository.save(db, person)
        return self.person_mapper.to_response(saved)

    def update_address(
        self,
        db: Session,
        organization_id: int,
        person_id: int,
        request: AddressRequest
    ) -> PersonResponse:
        person = self._get_person_for_organization(
            db,
            organization_id,
            person_id
        )

        if person.address is None:
            person.address = Address()

        self.address_mapper.update_entity(person.address, request)
        saved = self.person_repository.save(db, person)
        return self.person_mapper.to_response(saved)

    def _check_primary_email(self, db: Session, primary_email: str, exclude_id: int | None = None):
        if self.person_repository.primary_email_exists(db, primary_email, exclude_id):
            raise HTTPException(status_code=409, detail="Duplicate primary email")

    def _get_person_for_organization(
        self,
        db: Session,
        organization_id: int,
        person_id: int
    ):
        person = self.person_repository.find_by_id(db, person_id)

        if person is None or person.organization_id != organization_id:
            raise HTTPException(status_code=404, detail="Person not found")

        return person
