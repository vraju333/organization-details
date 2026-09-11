from fastapi import APIRouter, Depends, Response, status
from sqlalchemy.orm import Session

from database import get_db
from schemas.address_schema import AddressRequest
from schemas.email_schema import EmailDetailsRequest
from schemas.organization_schema import (
    OrganizationRequest,
    OrganizationResponse,
    OrganizationUpdateRequest
)
from schemas.person_schema import PersonRequest, PersonResponse, PersonUpdateRequest
from services.organization_service import OrganizationService
from services.person_service import PersonService

router = APIRouter(
    prefix="/api/organizations",
    tags=["Organizations"]
)

organization_service = OrganizationService()
person_service = PersonService()


@router.post("", response_model=OrganizationResponse, status_code=status.HTTP_201_CREATED)
def create_organization(
    request: OrganizationRequest,
    db: Session = Depends(get_db)
):
    return organization_service.create_organization(db, request)


@router.get("/{organization_id}", response_model=OrganizationResponse)
def get_organization(
    organization_id: int,
    db: Session = Depends(get_db)
):
    return organization_service.get_organization(db, organization_id)


@router.put("/{organization_id}", response_model=OrganizationResponse)
def update_organization(
    organization_id: int,
    request: OrganizationUpdateRequest,
    db: Session = Depends(get_db)
):
    return organization_service.update_organization(
        db,
        organization_id,
        request
    )


@router.delete("/{organization_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_organization(
    organization_id: int,
    db: Session = Depends(get_db)
):
    organization_service.delete_organization(db, organization_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.post(
    "/{organization_id}/persons",
    response_model=PersonResponse,
    status_code=status.HTTP_201_CREATED
)
def add_person(
    organization_id: int,
    request: PersonRequest,
    db: Session = Depends(get_db)
):
    return person_service.add_person(
        db,
        organization_id,
        request
    )


@router.put(
    "/{organization_id}/persons/{person_id}",
    response_model=PersonResponse
)
def update_person(
    organization_id: int,
    person_id: int,
    request: PersonUpdateRequest,
    db: Session = Depends(get_db)
):
    return person_service.update_person(
        db,
        organization_id,
        person_id,
        request
    )


@router.delete(
    "/{organization_id}/persons/{person_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_person(
    organization_id: int,
    person_id: int,
    db: Session = Depends(get_db)
):
    person_service.delete_person(
        db,
        organization_id,
        person_id
    )
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.patch(
    "/{organization_id}/persons/{person_id}/email",
    response_model=PersonResponse
)
def update_person_email(
    organization_id: int,
    person_id: int,
    request: EmailDetailsRequest,
    db: Session = Depends(get_db)
):
    return person_service.update_email(
        db,
        organization_id,
        person_id,
        request
    )


@router.patch(
    "/{organization_id}/persons/{person_id}/address",
    response_model=PersonResponse
)
def update_person_address(
    organization_id: int,
    person_id: int,
    request: AddressRequest,
    db: Session = Depends(get_db)
):
    return person_service.update_address(
        db,
        organization_id,
        person_id,
        request
    )
